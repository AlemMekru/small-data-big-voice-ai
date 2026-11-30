import io
import wave
import numpy as np


def analyze_audio(audio_bytes):

    with wave.open(io.BytesIO(audio_bytes), "rb") as wav:

        sample_rate = wav.getframerate()
        channels = wav.getnchannels()
        frames = wav.getnframes()
        sample_width = wav.getsampwidth()

        if sample_width != 2:
            raise ValueError("16-bit PCM WAV required.")

        samples = np.frombuffer(
            wav.readframes(frames),
            dtype="<i2"
        ).astype(np.float64) / 32768.0

    if samples.size == 0:
        raise ValueError("Empty audio recording.")

    return {
        "duration": frames / sample_rate,
        "sample_rate": sample_rate,
        "channels": channels,
        "peak_level": float(np.max(np.abs(samples))),
        "rms_level": float(np.sqrt(np.mean(samples ** 2))),
        "clipping_percent": float(
            np.mean(np.abs(samples) >= 0.999) * 100
        ),
        "low_amplitude_percent": float(
            np.mean(np.abs(samples) < 0.01) * 100
        )
    }