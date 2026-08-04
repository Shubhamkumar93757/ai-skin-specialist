import os, sys
from contextlib import contextmanager
import speech_recognition as sr
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', stream=sys.stdout)

@contextmanager
def suppress_stderr():
    with open(os.devnull, "w") as devnull:
        old_stderr = os.dup(sys.stderr.fileno())
        os.dup2(devnull.fileno(), sys.stderr.fileno())
        try:
            yield
        finally:
            os.dup2(old_stderr, sys.stderr.fileno())
            os.close(old_stderr)

def main():
    print("Initializing...")
    with suppress_stderr():
        recognizer = sr.Recognizer()
        source = sr.Microphone()
        source.__enter__()
    
    try:
        logging.info("Adjusting...")
        recognizer.adjust_for_ambient_noise(source, duration=0.1)
        logging.info("Done.")
    finally:
        with suppress_stderr():
            source.__exit__(None, None, None)

main()
