#step1: Record audio from microphone

#dependencies: ffmpeg, portaudio, pyaudio(commands avaibale in description)
import os
import sys
import logging
import warnings
from contextlib import contextmanager
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

# Suppress warnings from third-party libraries (e.g., pydub syntax warnings)
# warnings.filterwarnings("ignore")

# logging.basicConfig(level= logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# @contextmanager
# def suppress_stderr():
#     """Context manager to suppress standard error (used to hide ALSA/Jack warnings)."""
#     with open(os.devnull, "w") as devnull:
#         old_stderr = os.dup(sys.stderr.fileno())
#         os.dup2(devnull.fileno(), sys.stderr.fileno())
#         try:
#             yield
#         finally:
#             os.dup2(old_stderr, sys.stderr.fileno())
#             os.close(old_stderr)

# def record_audio(file_path, timeout=20, phrase_time_limit=None):
#     """ 
#     Simplified function to record audip from the microphone and save it as an MP3 file.

#     Args:
#     file_path(str): Path to save the recorded audio file.
#     timeout (int): Maximum time to wait for a phrase to start (in seconds).
#     phrase_time_limit (int): Maximum time for the phrase to be recorded (in seconds)

#     """
#     recognizer = sr.Recognizer()

#     # Suppress the ALSA and JACK warnings printed to stderr during PyAudio initialization
#     with suppress_stderr():
#         source = sr.Microphone()
#         source.__enter__()

#     try:
#         logging.info('Adjusting for ambient noise...')
#         recognizer.adjust_for_ambient_noise(source, duration=1)
#         logging.info('start speaking now...')
         
#         # record the audio
#         audio_data= recognizer.listen(source, timeout=timeout, phrase_time_limit= phrase_time_limit)
#         logging.info('Recording complete...')

#         # convert the recorded audio to an MP3 file\
#         wav_data = audio_data.get_wav_data()
#         audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
#         audio_segment.export(file_path, format='mp3', bitrate='128k')

#         logging.info(f'Audio saved to {file_path}')
#     finally:
#         with suppress_stderr():
#             source.__exit__(None, None, None)

# audio_filepath= 'patient_voice_test.mp3'

# record_audio(audio_filepath, timeout=20, phrase_time_limit=10)


# # step2: convert audio to text
# from groq import Groq
# import os
# from dotenv import load_dotenv

# load_dotenv()

# groq_api_key = os.environ.get('GROQ_API_KEY')

# client = Groq(api_key=groq_api_key)
# with open(audio_filepath, 'rb') as audio_file:
#     transcription = client.audio.transcriptions.create(
#         file= audio_file,
#         model= os.environ.get('WHISPER_MODEL','whisper-large-v3'),

#     )
#     print(transcription.text)


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Simplified function to record audio from the microphone and save it as an MP3 file.

    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_lfimit (int): Maximum time for the phrase to be recorded (in seconds).
    """
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        logging.info("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        logging.info("Start speaking now...")
        
        # Record the audio
        audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        logging.info("Recording complete.")
        
        # Convert the recorded audio to an MP3 file
        wav_data = audio_data.get_wav_data()
        audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
        audio_segment.export(file_path, format="mp3", bitrate="128k")
        
        logging.info(f"Audio saved to {file_path}")

audio_filepath="patient_voice_test.mp3"
#record_audio(audio_filepath, timeout=20, phrase_time_limit=10)


# Step2: Convert audio to text
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

def transcribe_patient_voice(audio_filepath):
    groq_api_key = os.environ.get("GROQ_API_KEY")

    client = Groq(api_key=groq_api_key)
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model=os.environ.get("WHISPER_MODEL", "whisper-large-v3"),
        )

    return transcription.text