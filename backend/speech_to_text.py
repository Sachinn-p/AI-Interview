# speech_to_text.py
import whisper
import os
from dotenv import load_dotenv

load_dotenv()

# Load Whisper model from environment (default: base)
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "turbo")
model = whisper.load_model(WHISPER_MODEL)

def transcribe(audio_path):
    result = model.transcribe(audio_path)
    return result['text']
                                            