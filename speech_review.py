import streamlit as st


def render_speech_review(audio_id):

    st.divider()
    st.subheader("Human Speech Evaluation")

    st.caption(
        "Evaluate pronunciation, phonetics, prosody "
        "and natural speech characteristics."
    )

    col1, col2, col3 = st.columns(3)

    dimensions = [
        "Pronunciation",
        "Intonation",
        "Rhythm",
        "Fluency",
        "Naturalness",
        "Intelligibility"
    ]

    ratings = {}

    for index, dimension in enumerate(dimensions):

        column = [col1, col2, col3][index % 3]

        ratings[dimension] = column.slider(
            dimension,
            1, 5, 3,
            key=f"speech_{audio_id}_{dimension}"
        )

    errors = st.multiselect(
        "Speech Annotation Categories",
        [
            "Pronunciation Error",
            "Incorrect Stress",
            "Unnatural Intonation",
            "Irregular Rhythm",
            "Unnatural Pause",
            "Hesitation",
            "Repetition",
            "Missing Speech",
            "Background Noise",
            "Overlapping Speech",
            "Audio Clipping",
            "Other"
        ],
        key=f"speech_errors_{audio_id}"
    )

    phonetic_notes = st.text_area(
        "Phonetic & Prosodic Notes",
        placeholder="Describe specific sounds, pitch, stress or rhythm...",
        key=f"phonetics_{audio_id}"
    )

    feedback = st.text_area(
        "Linguistic Feedback",
        placeholder="Describe the speech quality and suggested improvements...",
        key=f"speech_feedback_{audio_id}"
    )

    return {
        "ratings": ratings,
        "error_categories": errors,
        "phonetic_notes": phonetic_notes,
        "reviewer_feedback": feedback
    }


def render_segment_annotation(audio_id, start, end):

    key = f"segments_{audio_id}"

    if key not in st.session_state:
        st.session_state[key] = []

    st.subheader("Segment Annotation")

    speaker = st.selectbox(
        "Speaker",
        ["Speaker A", "Speaker B", "Speaker C", "Unknown"],
        key=f"speaker_{audio_id}"
    )

    tone = st.selectbox(
        "Emotional Tone",
        ["Neutral", "Questioning", "Happy", "Sad",
         "Angry", "Apologetic", "Uncertain"],
        key=f"tone_{audio_id}"
    )

    errors = st.multiselect(
        "Error Categories",
        ["Pronunciation error",
         "Incorrect intonation",
         "Incorrect transcription",
         "Missing word",
         "Unnatural rhythm",
         "Background noise",
         "Overlapping speech"],
        key=f"segment_errors_{audio_id}"
    )

    transcription = st.text_area(
        "Segment Transcription / Correction",
        key=f"segment_text_{audio_id}"
    )

    notes = st.text_area(
        "Annotation Notes",
        key=f"segment_notes_{audio_id}"
    )

    if st.button(
        "Add Segment Annotation",
        key=f"add_segment_{audio_id}"
    ):

        record = {
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(end - start, 3),
            "speaker": speaker,
            "tone": tone,
            "error_categories": errors,
            "transcription": transcription,
            "notes": notes
        }

        st.session_state[key].append(record)

        st.success("Segment annotation added!")

    if st.session_state[key]:
        st.subheader("Annotated Segments")
        st.dataframe(st.session_state[key])
