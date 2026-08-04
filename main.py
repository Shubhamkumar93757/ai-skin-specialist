import os
import shutil
from pathlib import Path
from fastapi import FastAPI, Request, File, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from voice_of_the_patient import transcribe_patient_voice
from brain_of_the_doctor import brain_of_the_doctor
from voice_of_the_doctor import convert_text_to_doctor_audio

app = FastAPI(title="AI Skin Specialist")

# We will serve generated files from a static directory
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/analyze")
async def analyze_concern(
    audio: UploadFile = File(...),
    image: UploadFile = File(None),
    video: UploadFile = File(None)
):
    # Save uploaded files temporarily
    audio_path = f"static/temp_{audio.filename}"
    with open(audio_path, "wb") as f:
        shutil.copyfileobj(audio.file, f)
        
    image_path = None
    if image and image.filename:
        image_path = f"static/temp_{image.filename}"
        with open(image_path, "wb") as f:
            shutil.copyfileobj(image.file, f)
            
    video_path = None
    if video and video.filename:
        video_path = f"static/temp_{video.filename}"
        with open(video_path, "wb") as f:
            shutil.copyfileobj(video.file, f)

    try:
        # 1. Transcribe audio
        patient_text = transcribe_patient_voice(audio_path)
        
        # 2. Get Doctor's response
        doctor_text = brain_of_the_doctor(
            patient_text=patient_text,
            image_filepath=image_path,
            video_filepath=video_path
        )
        
        # 3. Generate Doctor's Voice
        # We save it to static so the frontend can access it via URL
        doctor_audio_path = Path("static/doctor_response.mp3")
        convert_text_to_doctor_audio(doctor_text, output_filepath=doctor_audio_path)
        
        return JSONResponse({
            "patient_text": patient_text,
            "doctor_text": doctor_text,
            "audio_url": "/static/doctor_response.mp3"
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse({"error": str(e)}, status_code=500)
    finally:
        # Clean up temporary uploaded files (keep the generated doctor audio for playback)
        if os.path.exists(audio_path): os.remove(audio_path)
        if image_path and os.path.exists(image_path): os.remove(image_path)
        if video_path and os.path.exists(video_path): os.remove(video_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)