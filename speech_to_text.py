import os
import requests

from dotenv import load_dotenv

load_dotenv()

SPEECH_MODEL = "grok-voice-transcribe-2.0"
STT_URL = "https://api.x.ai/v1/stt"


def transcribe_audio(
    audio_bytes,
    filename,
    mime_type="audio/wav",
    language=None
):

    headers = {
        "Authorization": f"Bearer {os.environ['XAI_API_KEY']}"
    }

    params = {
        "model": SPEECH_MODEL,
        "filler_words": "true"
    }

    if language:
        params["language"] = language

    files = {
        "file": (
            filename,
            audio_bytes,
            mime_type
        )
    }

    response = requests.post(
        STT_URL,
        headers=headers,
        data=params,
        files=files,
        timeout=120
    )

    response.raise_for_status()

    return response.json()