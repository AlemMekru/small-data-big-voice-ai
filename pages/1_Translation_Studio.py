import streamlit as st
from grok import generate, MODEL
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone
from language_config import (
    get_languages,
    get_default_target_language
)

st.set_page_config(
    page_title="Small Data. Big Voice.",
    page_icon="🌐",
    layout="wide"
)

st.title("Small Data. Big Voice.")
st.subheader("AI for the Linguistic Frontier")

st.markdown(
    "*Every language deserves an intelligent voice.*"
)

st.caption(f"Powered by xAI | Model: {MODEL}")

st.divider()

st.header("Translation & Localization Studio")

col1, col2 = st.columns(2)

with col1:
    source_language = st.text_input(
        "Source language", "English"
    )

with col2:
    languages = get_languages()

    language_options = {
        language["code"]: language["name"]
        for language in languages
    }

    language_codes = list(language_options.keys())

    default_code = get_default_target_language()

    selected_code = st.selectbox(
        "Target language",
        options=language_codes,
        format_func=lambda code: language_options[code],
        index=language_codes.index(default_code)
    )

    target_language = language_options[selected_code]

source_text = st.text_area(
    "Source text",
    height=150,
    placeholder="Enter text to translate..."
)

if st.button("Generate Translation", type="primary"):

    if not source_text.strip() or not target_language.strip():
        st.warning("Please enter text and a target language.")

    else:
        with st.spinner("Generating translation with Grok..."):

            prompt = f"""
            Translate the following text
            from {source_language} to {target_language}.

            Preserve meaning, cultural context,
            naturalness and appropriate language register.

            Return only the translation.

            Text:
            {source_text}
            """

            try:
                translation = generate(prompt)

                st.session_state["translation"] = translation

                st.session_state["sample"] = {
                    "sample_id": str(uuid.uuid4()),
                    "source_language": source_language,
                    "target_language": target_language,
                    "source_text": source_text,
                    "model": MODEL,
                    "model_translation": translation
                }
            except Exception as error:
                st.error(f"Generation failed: {type(error).__name__}")

if "translation" in st.session_state:
    st.subheader("Grok Translation")
    st.write(st.session_state["translation"])
    
if "sample" in st.session_state:
    sample = st.session_state["sample"]
    sample_id = sample["sample_id"]

    st.divider()
    st.header("Human Linguistic Evaluation")

    st.caption(
        "Evaluate, accept, correct or reject "
        "AI-generated translations."
    )

    st.write("Original source:", sample["source_text"])

    decision = st.radio(
        "Review Decision",
        ["Accept", "Correct", "Reject"],
        horizontal=True,
        key=f"decision_{sample_id}"
    )

    corrected_translation = None
    errors = []

    if decision == "Accept":

        st.success(
            "Translation accepted. No correction required."
        )

        corrected_translation = sample["model_translation"]

    elif decision == "Correct":

        corrected_translation = st.text_area(
            "Human-corrected translation",
            value=sample["model_translation"],
            height=150,
            key=f"correction_{sample_id}"
        )

    else:

        st.warning(
            "Translation rejected. Explain the reason below."
        )

    if decision != "Accept":

        errors = st.multiselect(
            "Identified Error Categories",
            [
                "Mistranslation",
                "Literal Translation",
                "Grammatical Error",
                "Unnatural Expression",
                "Cultural Inaccuracy",
                "Incorrect Terminology",
                "Missing Information",
                "Added Information",
                "Inappropriate Language Register",
                "Other"
            ],
            key=f"errors_{sample_id}_{decision}"
        )

    default_score = {
        "Accept": 5,
        "Correct": 3,
        "Reject": 1
    }[decision]

    col1, col2, col3 = st.columns(3)

    with col1:
        accuracy = st.slider(
            "Semantic Accuracy", 1, 5, default_score,
            key=f"accuracy_{sample_id}_{decision}"
        )

    with col2:
        fluency = st.slider(
            "Linguistic Fluency", 1, 5, default_score,
            key=f"fluency_{sample_id}_{decision}"
        )

    with col3:
        cultural_accuracy = st.slider(
            "Cultural Appropriateness", 1, 5, default_score,
            key=f"culture_{sample_id}_{decision}"
        )

    feedback = st.text_area(
        "Reviewer Feedback",
        value=(
            "Accurate and natural translation. "
            "No correction required."
            if decision == "Accept" else ""
        ),
        key=f"feedback_{sample_id}_{decision}"
    )

    confidence = st.slider(
        "Reviewer Confidence (%)", 0, 100, 80,
        key=f"confidence_{sample_id}_{decision}"
    )

    confirmed = st.checkbox(
        "I have personally reviewed this translation and ratings.",
        key=f"confirmed_{sample_id}_{decision}"
    )

    st.divider()
    st.header("Training Dataset")

    saved_key = f"saved_{sample_id}"

    if st.button(
        "Save Human Feedback",
        type="primary",
        disabled=st.session_state.get(saved_key, False)
    ):

        if not confirmed:
            st.warning("Please confirm your human review.")

        elif decision == "Correct" and (
            not corrected_translation.strip()
            or not errors
            or not feedback.strip()
        ):
            st.warning(
                "Provide a correction, error categories "
                "and reviewer feedback."
            )

        elif decision == "Reject" and not feedback.strip():
            st.warning("Please explain why you rejected it.")

        else:

            record = {
                **sample,
                "annotation_id": str(uuid.uuid4()),
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "task_type": "translation_localization",
                "review_decision": decision.lower(),
                "human_translation": corrected_translation,
                "ratings": {
                    "semantic_accuracy": accuracy,
                    "linguistic_fluency": fluency,
                    "cultural_appropriateness": cultural_accuracy
                },
                "error_categories": errors,
                "reviewer_feedback": feedback,
                "reviewer_confidence": confidence,
                "annotation_type": "human_review"
            }

            data_dir = Path("data")
            data_dir.mkdir(exist_ok=True)

            with open(
                data_dir / "feedback.jsonl",
                "a",
                encoding="utf-8"
            ) as file:
                file.write(
                    json.dumps(record, ensure_ascii=False)
                    + "\n"
                )

            st.session_state[saved_key] = True
            st.rerun()

    if st.session_state.get(saved_key, False):
        st.success("Human feedback saved successfully!")

    dataset = Path("data/feedback.jsonl")

    if dataset.exists():

        content = dataset.read_bytes()

        st.metric(
            "Saved Human Annotations",
            len(content.splitlines())
        )

        st.download_button(
            label="Download Training Dataset (JSONL)",
            data=content,
            file_name="feedback.jsonl",
            mime="application/jsonl"
        )
