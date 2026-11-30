import streamlit as st
from audio_quality import analyze_audio
import hashlib
from speech_review import render_speech_review

st.set_page_config(
    page_title="Voice Studio",
    page_icon="🎙️",
    layout="wide"
)

st.title("Voice & Audio Studio")

st.caption(
    "Collect natural speech samples for low-resource "
    "and underrepresented language AI training."
)

st.divider()

language = st.text_input("Speech Language")

recording_type = st.selectbox(
    "Recording Type",
    [
        "Natural Conversation",
        "Scripted Speech",
        "Narration",
        "Voice Acting",
        "Pronunciation Sample"
    ]
)

audio_source = st.radio(
    "Audio Source",
    ["Record Voice", "Upload Audio"],
    horizontal=True
)

if audio_source == "Record Voice":
    audio = st.audio_input("Record your voice")
else:
    audio = st.file_uploader(
        "Upload audio",
        type=["wav", "mp3", "ogg", "m4a"]
    )

if audio is not None:

    st.subheader("Audio Playback")

    st.audio(audio)
    st.subheader("Automated Audio Quality Analysis")

    try:
        quality = analyze_audio(audio.getvalue())

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Duration",
            f"{quality['duration']:.2f} sec"
        )

        col2.metric(
            "Sample Rate",
            f"{quality['sample_rate']} Hz"
        )

        col3.metric(
            "Channels",
            quality["channels"]
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "Peak Level",
            f"{quality['peak_level']:.3f}"
        )

        col5.metric(
            "RMS Level",
            f"{quality['rms_level']:.3f}"
        )

        col6.metric(
            "Potential Clipping",
            f"{quality['clipping_percent']:.2f}%"
        )

        st.caption(
            f"Low-amplitude samples: "
            f"{quality['low_amplitude_percent']:.2f}%"
        )

        if quality["clipping_percent"] > 0:
            st.warning("Potential audio clipping detected.")
        else:
            st.success("No near-full-scale samples detected.")

    except Exception:
        st.info(
            "Automatic quality analysis currently "
            "supports 16-bit PCM WAV recordings."
        )

    transcript = st.text_area(
        "Human Transcription",
        height=150,
        placeholder="Transcribe the speech in its original language..."
    )

    st.download_button(
        "Download Audio",
        data=audio.getvalue(),
        file_name=audio.name,
        mime=audio.type
    )

    audio_id = hashlib.sha256(audio.getvalue()).hexdigest()

    speech_review = render_speech_review(audio_id)