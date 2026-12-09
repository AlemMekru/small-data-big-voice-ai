import streamlit as st
from audio_quality import analyze_audio
import hashlib
from speech_review import (
    render_speech_review,
    render_segment_annotation
)
from dataset_store import save_speech_sample
from speech_to_text import transcribe_audio, SPEECH_MODEL
from transcription_metrics import evaluate_transcription
from waveform import render_waveform, extract_audio_segment
from language_config import (
    get_speech_languages,
    get_default_target_language
)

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

languages = get_speech_languages()

language_options = {
    item["code"]: item["name"]
    for item in languages
}

language_codes = list(language_options.keys())

default_code = get_default_target_language()

selected_code = st.selectbox(
    "Speech Language",
    options=language_codes,
    format_func=lambda code: language_options[code],
    index=language_codes.index(default_code)
)

language = language_options[selected_code]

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
    st.subheader("Interactive Audio Waveform")

    
    waveform_id = hashlib.sha256(audio.getvalue()).hexdigest()

    selected_segment = render_waveform(
        audio.getvalue(),
        waveform_id
    )

    if selected_segment is not None:

        start, end = selected_segment

        st.subheader("Selected Segment Playback")

        segment_audio = extract_audio_segment(
            audio.getvalue(),
            start,
            end
        )

        st.audio(segment_audio, format="audio/wav")

        st.caption(
            f"Segment duration: {end - start:.2f} seconds"
        )
        render_segment_annotation(
            waveform_id,
            start,
            end
        )

    st.subheader("Automated Audio Quality Analysis")

    quality = None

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

        st.divider()
    st.subheader("Grok Automatic Transcription")

    st.caption(f"Speech model: {SPEECH_MODEL}")

    stt_id = hashlib.sha256(
        audio.getvalue()
    ).hexdigest()

    stt_key = f"grok_transcript_{stt_id}"

    api_consent = st.checkbox(
        "I authorize sending this recording to xAI "
        "for automatic transcription.",
        key=f"api_consent_{stt_id}"
    )

    if st.button(
        "Transcribe with Grok",
        type="primary",
        disabled=not api_consent
    ):

        with st.spinner("Grok is transcribing the audio..."):

            try:
                result = transcribe_audio(
                    audio_bytes=audio.getvalue(),
                    filename=audio.name,
                    mime_type=audio.type
                )

                st.session_state[stt_key] = result

            except Exception as error:
                st.error(
                    f"Transcription failed: "
                    f"{type(error).__name__}"
                )

    if stt_key in st.session_state:

        result = st.session_state[stt_key]

        st.markdown("**Grok Transcription**")

        st.write(result.get("text") or "No speech detected.")

        st.caption(
            f"Detected language: "
            f"{result.get('language', 'Unknown')}"
        )

        if result.get("words"):

            with st.expander("Word-level timestamps"):
                st.dataframe(result["words"])

    transcript = st.text_area(
        "Human Transcription",
        height=150,
        placeholder="Transcribe the speech in its original language...",
        key=f"human_transcript_{stt_id}"
    )

    st.download_button(
        "Download Audio",
        data=audio.getvalue(),
        file_name=audio.name,
        mime=audio.type
    )

    audio_id = hashlib.sha256(audio.getvalue()).hexdigest()

    transcription_metrics = None
    grok_result = st.session_state.get(stt_key)

    if grok_result is not None and transcript.strip():

        st.divider()
        st.subheader("AI Transcription Error Analysis")

        hypothesis = grok_result.get("text")

        if isinstance(hypothesis, str):

            try:
                transcription_metrics = evaluate_transcription(
                    reference=transcript,
                    hypothesis=hypothesis
                )

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Word Error Rate",
                    f"{transcription_metrics['wer']:.1%}"
                )

                col2.metric(
                    "Character Error Rate",
                    f"{transcription_metrics['cer']:.1%}"
                )

                col3.metric(
                    "Word Errors",
                    transcription_metrics["word_errors"]
                )

                st.caption(
                    "Lower error rates indicate closer agreement "
                    "with the human reference transcription."
                )

            except ValueError as error:
                st.warning(str(error))

    speech_review = render_speech_review(audio_id)


    st.divider()
    st.subheader("Speech Training Dataset")

    decision = st.radio(
        "Final Review Decision",
        ["Accept", "Needs Correction", "Reject"],
        horizontal=True,
        index=None,
        key=f"review_decision_{audio_id}"
    )

    if quality and (
        quality["duration"] < 1
        or quality["peak_level"] < 0.01
    ):
        st.warning(
            "Recording is unusually short or quiet. "
            "Review carefully before accepting."
        )

    consent = st.checkbox(
        "I have permission to store and use this recording "
        "for AI training and evaluation.",
        key=f"consent_{audio_id}"
    )

    confirmed = st.checkbox(
        "I have personally reviewed this speech sample.",
        key=f"confirmed_{audio_id}"
    )

    saved_key = f"speech_saved_{audio_id}"

    if st.button(
        "Save Speech Annotation",
        type="primary",
        disabled=st.session_state.get(saved_key, False)
    ):

        if not language.strip():
            st.warning("Enter the speech language.")

        elif decision is None:
            st.warning("Select a review decision.")

        elif not consent or not confirmed:
            st.warning("Confirm consent and human review.")

        elif decision != "Reject" and not transcript.strip():
            st.warning("Enter the human transcription.")

        elif decision != "Accept" and not speech_review[
            "reviewer_feedback"
        ].strip():
            st.warning("Explain the linguistic issues.")

        elif decision == "Accept" and speech_review[
            "error_categories"
        ]:
            st.warning("Clear errors or change your decision.")

        else:
            review = {
                **speech_review,
                "segment_annotations": st.session_state.get(
                    f"segments_{audio_id}", []
                ),
                "review_decision": decision,
                "consent_confirmed": consent,
                "human_review_confirmed": confirmed,
                "ai_transcription": {
                    "provider": "xAI",
                    "requested_model": SPEECH_MODEL,
                    "text": grok_result.get("text"),
                    "detected_language": grok_result.get("language"),
                    "word_timestamps": grok_result.get("words", []),
                    "metrics": transcription_metrics
                } if grok_result is not None else None
            }

            try:
                save_speech_sample(
                    audio_bytes=audio.getvalue(),
                    filename=audio.name,
                    language=language,
                    recording_type=recording_type,
                    transcript=transcript,
                    quality=quality,
                    review=review
                )

                st.session_state[saved_key] = True
                st.rerun()

            except (ValueError, OSError) as error:
                st.error(f"Unable to save: {error}")

    if st.session_state.get(saved_key, False):
        st.success("Speech annotation saved successfully!")
