
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Human Behaviour Recognition",
    page_icon="🎥",
    layout="wide"
)

# Project heading
st.title("Human Behaviour Recognition")

# Project description
st.write(
    "Abnormal Activity Detection Using Video Analytics"
)

st.divider()

# Welcome section
st.header("Welcome to our AI Surveillance System")

st.info(
    "Upload a CCTV video to analyze human behaviour "
    "and detect unusual activities."
)

# Video upload
uploaded_video = st.file_uploader(
    "Upload CCTV Video",
    type=["mp4", "avi", "mov"]
)

if uploaded_video is not None:
    st.success("Video uploaded successfully!")
    st.video(uploaded_video)
