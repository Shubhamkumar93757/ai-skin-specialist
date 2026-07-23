#step1: Record audio from microphone

#dependencies: ffmpeg, portaudio, pyaudio(commands avaibale in description)
import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

logging.basicConfig(level= logging.INFO, format='%(asctiime)s-%(levelname)s-%(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """ 
    Simplified function to record audip from the microphone and save it as an MP3 file.

    Args:
    file_path(str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_limit (int): Maximum time for the phrase to be recorded (in seconds)

    """
    recognizer = sre_compile.recognizer()

    with sr.microphone() as source:
        logging.info('Adjusting for ambient noise...')
        recognizer.adjust_for_ambient_noise(source, duration=1)
        logging.info('start speaking now...')
         