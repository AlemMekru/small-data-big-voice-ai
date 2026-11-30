import streamlit as st

st.set_page_config(
    page_title="Small Data. Big Voice.",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Small Data. Big Voice.")
st.subheader("AI for the Linguistic Frontier")

st.markdown(
    "### *Every language deserves an intelligent voice.*"
)

st.divider()

st.header("Our Mission")

st.write(
    "Bridging language barriers in artificial intelligence "
    "through human-guided training, natural speech and "
    "linguistic representation for low-resource and "
    "underrepresented languages."
)

st.divider()

st.header("AI Training Workbench")

st.page_link(
    "pages/1_Translation_Studio.py",
    label="Translation & Localization Studio",
    icon="🌐"
)

st.write(
    "Evaluate multilingual AI translations, provide human "
    "corrections and generate structured training datasets."
)

st.divider()

st.caption(
    "Open-source | Human-in-the-loop | Grok API integration"
)

st.caption(
    "An independent research project. Not affiliated with xAI."
)