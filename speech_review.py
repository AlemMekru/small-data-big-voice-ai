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