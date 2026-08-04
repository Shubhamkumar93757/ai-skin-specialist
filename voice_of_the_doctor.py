#step 1: create api key



#step 2: create client and send request
from asyncio import subprocess
from deepgram import DeepgramClient
import os
from dotenv import load_dotenv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DOCTOR_AUDIO = BASE_DIR / "doctor_response.mp3"
def convert_text_to_doctor_audio(text, output_filepath=DEFAULT_DOCTOR_AUDIO):
    deepgram_api_key = os.environ.get("DEEPGRAM_API_KEY")
    deepgram = DeepgramClient(api_key=deepgram_api_key)
    audio = deepgram.speak.v1.audio.generate(
        text=text,
        model=os.environ.get("DEEPGRAM_TTS_MODEL", "aura-2-thalia-en"),
        encoding="mp3",
    )

    output_filepath = Path(output_filepath)
    with output_filepath.open("wb") as file:
        for chunk in audio:
            file.write(chunk)

    return output_filepath

import subprocess
import platform
def play_audio(audio_filepath):
    audio_filepath = str(audio_filepath)

    if platform.system() == "Darwin":
        subprocess.run(["afplay", audio_filepath], check=False)
    elif platform.system() == "Windows":
        os.startfile(audio_filepath)
    else:
        subprocess.run(["xdg-open", audio_filepath], check=False)









# text = 'hi, my name is shubham , how are you? and what is your name?  '

# load_dotenv()

# api_key= os.environ.get('DEEPGRAM_API_KEY')

# deepgram = DeepgramClient(api_key= api_key)
# audio = deepgram.speak.v1.audio.generate(
#     text= text,
#     model='aura-2-thalia-en',
#     encoding='mp3',
# )

# #step 3: save audio
# from pathlib import Path

# audio_file ='test-output.mp3'
# audio_path = Path(__file__).with_name(audio_file)
# with audio_path.open('wb') as file:
#     for chunk in audio:
#         file.write(chunk)

# # step 4: play audio

# import platform
# import subprocess

# if platform.system()== 'Darwin': # macOS 
#     subprocess.run(['afplay',str(audio_path)])
# elif platform.system() == 'Windows':
#     os.startfile(audio_path)
# else: #Linux
#     subprocess.run(['mpg123', '-q', str(audio_path)])



