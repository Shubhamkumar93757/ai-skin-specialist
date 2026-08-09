import os
import shutil
from pathlib import Path
from fastapi import FastAPI, Request, File, UploadFile, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from voice_of_the_patient import transcribe_patient_voice
from brain_of_the_doctor import brain_of_the_doctor, prepare_media_content
from voice_of_the_doctor import convert_text_to_doctor_audio
import history_db

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


app = FastAPI(title="AI Skin Specialist")

# We will serve generated files from a static directory
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

executor = ThreadPoolExecutor(max_workers=8)

@app.on_event('startup')
async def on_startup():
    history_db.init_db()

def _save_upload(upload_file, dest_path: str)-> str:
    '''Blocking helper: stream an UploadFile"s contents to disk.''' 
    with open(dest_path, 'wb') as f:
        shutil.copyfileobj(upload_file.file, f)
    return dest_path       




@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/api/history")
async def get_history(username: str):
    """Return this user's past consultations, most recent first."""
    if not username or not username.strip():
        return JSONResponse({"error": "username is required"}, status_code=400)
    loop = asyncio.get_event_loop()
    history = await loop.run_in_executor(executor, history_db.get_history, username)
    return JSONResponse({"history": history})



@app.post("/api/analyze")
async def analyze_concern(
    username: str = Form(...),
    audio: UploadFile = File(...),
    image: UploadFile = File(None),
    video: UploadFile = File(None),
):
    if not username or not username.strip():
        return JSONResponse({"error": "username is required"}, status_code=400)
 
    loop = asyncio.get_event_loop()
 
    # Unique-ish suffix so concurrent requests from different users don't
    # collide on the same temp filename.
    suffix = f"{int(time.time() * 1000)}_{os.urandom(3).hex()}"
 
    audio_path = f"static/temp_{suffix}_{audio.filename}"
    image_path = f"static/temp_{suffix}_{image.filename}" if image and image.filename else None
    video_path = f"static/temp_{suffix}_{video.filename}" if video and video.filename else None
    doctor_audio_path = Path(f"static/doctor_response_{suffix}.mp3")
 
    try:
        # --- Stage 1: save all uploaded files concurrently (independent I/O) ---
        save_tasks = [loop.run_in_executor(executor, _save_upload, audio, audio_path)]
        if image and image.filename:
            save_tasks.append(loop.run_in_executor(executor, _save_upload, image, image_path))
        if video and video.filename:
            save_tasks.append(loop.run_in_executor(executor, _save_upload, video, video_path))
        await asyncio.gather(*save_tasks)
 
        # --- Stage 2: transcribe audio AND base64-encode image/video concurrently ---
        # Encoding the media doesn't depend on the transcript, so it doesn't
        # need to wait for step 2's result the way step 3 (the AI call) does.
        transcribe_task = loop.run_in_executor(executor, transcribe_patient_voice, audio_path)
        media_task = loop.run_in_executor(executor, prepare_media_content, image_path, video_path)
        patient_text, media_content = await asyncio.gather(transcribe_task, media_task)
 
        # --- Stage 3: get the doctor's text response (needs patient_text + media_content) ---
        doctor_text = await loop.run_in_executor(
            executor, brain_of_the_doctor, patient_text, None, None, media_content
        )
 
        # --- Stage 4: synthesize the doctor's voice (needs doctor_text) ---
        await loop.run_in_executor(
            executor, convert_text_to_doctor_audio, doctor_text, doctor_audio_path
        )
 
        audio_url = f"/static/{doctor_audio_path.name}"
 
        # --- Save this consultation to the user's history (off the event loop) ---
        await loop.run_in_executor(
            executor,
            history_db.save_query,
            username,
            patient_text,
            doctor_text,
            audio_url,
            bool(image_path),
            bool(video_path),
        )
 
        return JSONResponse({
            "patient_text": patient_text,
            "doctor_text": doctor_text,
            "audio_url": audio_url,
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse({"error": str(e)}, status_code=500)
    finally:
        # Clean up temporary uploaded files (keep the generated doctor audio for playback)
        if os.path.exists(audio_path):
            os.remove(audio_path)
        if image_path and os.path.exists(image_path):
            os.remove(image_path)
        if video_path and os.path.exists(video_path):
            os.remove(video_path)
 
 
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)










# @app.post("/api/analyze")
# async def analyze_concern(
#     audio: UploadFile = File(...),
#     image: UploadFile = File(None),
#     video: UploadFile = File(None)
# ):
#     # Save uploaded files temporarily
#     audio_path = f"static/temp_{audio.filename}"
#     with open(audio_path, "wb") as f:
#         shutil.copyfileobj(audio.file, f)
        
#     image_path = None
#     if image and image.filename:
#         image_path = f"static/temp_{image.filename}"
#         with open(image_path, "wb") as f:
#             shutil.copyfileobj(image.file, f)
            
#     video_path = None
#     if video and video.filename:
#         video_path = f"static/temp_{video.filename}"
#         with open(video_path, "wb") as f:
#             shutil.copyfileobj(video.file, f)

#     try:
#         # 1. Transcribe audio
#         patient_text = transcribe_patient_voice(audio_path)
        
#         # 2. Get Doctor's response
#         doctor_text = brain_of_the_doctor(
#             patient_text=patient_text,
#             image_filepath=image_path,
#             video_filepath=video_path
#         )
        
#         # 3. Generate Doctor's Voice
#         # We save it to static so the frontend can access it via URL
#         doctor_audio_path = Path("static/doctor_response.mp3")
#         convert_text_to_doctor_audio(doctor_text, output_filepath=doctor_audio_path)
        
#         return JSONResponse({
#             "patient_text": patient_text,
#             "doctor_text": doctor_text,
#             "audio_url": "/static/doctor_response.mp3"
#         })
#     except Exception as e:
#         import traceback
#         traceback.print_exc()
#         return JSONResponse({"error": str(e)}, status_code=500)
#     finally:
#         # Clean up temporary uploaded files (keep the generated doctor audio for playback)
#         if os.path.exists(audio_path): os.remove(audio_path)
#         if image_path and os.path.exists(image_path): os.remove(image_path)
#         if video_path and os.path.exists(video_path): os.remove(video_path)

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)