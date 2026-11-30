import json
import uuid
import hashlib

from pathlib import Path
from datetime import datetime, timezone


DATA_DIR = Path(__file__).resolve().parent / "data"
AUDIO_DIR = DATA_DIR / "audio"


def save_speech_sample(
    audio_bytes,
    filename,
    language,
    recording_type,
    transcript,
    quality,
    review
):

    DATA_DIR.mkdir(exist_ok=True)
    AUDIO_DIR.mkdir(exist_ok=True)

    audio_id = hashlib.sha256(audio_bytes).hexdigest()

    extension = Path(filename).suffix.lower()

    if extension not in [".wav", ".mp3", ".ogg", ".m4a"]:
        raise ValueError("Unsupported audio format.")

    audio_path = AUDIO_DIR / f"{audio_id}{extension}"

    if not audio_path.exists():
        audio_path.write_bytes(audio_bytes)

    record = {
        "sample_id": audio_id,
        "annotation_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "task_type": "speech_annotation",
        "language": language,
        "recording_type": recording_type,
        "audio_file": audio_path.relative_to(DATA_DIR).as_posix(),
        "human_transcription": transcript,
        "audio_quality": quality,
        "human_evaluation": review,
        "annotation_type": "human_review"
    }

    with open(
        DATA_DIR / "speech_annotations.jsonl",
        "a",
        encoding="utf-8"
    ) as file:
        file.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )

    return record