import streamlit as st
import requests
from streamlit_mic_recorder import mic_recorder

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "recorder_key" not in st.session_state:
    st.session_state.recorder_key = 0

st.title("🎤 Practice Mode")

# Authentication check
if "token" not in st.session_state or not st.session_state.token:
    st.warning("Please login first.")
    st.stop()

# Generate topic using backend API
if st.button("🎲 Generate Topic"):

    with st.spinner("Generating topic..."):

        response = requests.get("http://127.0.0.1:8000/generate-topic")

        if response.status_code == 200:
            st.session_state.current_topic = response.json()["topic"]
        else:
            st.error("Failed to generate topic")

# Initialize audio storage
if "audio_data" not in st.session_state:
    st.session_state.audio_data = None

# Show topic
if "current_topic" in st.session_state:

    st.subheader("Your Topic:")
    st.info(st.session_state.current_topic)

    st.subheader("🎤 Record Your Speech")

    # Mic recorder
    audio = mic_recorder(
    start_prompt="🗣️ Start recording",
    stop_prompt="⏹ Stop recording",
    key=f"recorder_{st.session_state.recorder_key}"
)

    # Save recording
    if audio:
        st.session_state.audio_data = audio["bytes"]
        st.success("✅ Audio recorded successfully!")

# Show controls if audio exists
if st.session_state.audio_data:

    st.audio(st.session_state.audio_data)

    col1, col2 = st.columns(2)

    # Record again
    with col1:
       if st.button("🔁 Record Again"):
        st.session_state.audio_data = None
        st.session_state.recorder_key += 1
        st.rerun()
        
    # Submit for analysis
    with col2:
        if st.button("📤 Submit for Analysis"):

            with st.spinner("Analyzing your speech..."):

                files = {
                    "file": ("speech.wav", st.session_state.audio_data, "audio/wav")
                }

                response = requests.post(
                    "http://127.0.0.1:8000/analyze-speech",
                    files=files,
                    headers={
                        "Authorization": f"Bearer {st.session_state.token}"
                }
                )
              

                if response.status_code == 200:
                   st.session_state.analysis_result = response.json()
                else:
                    st.error("Speech analysis failed.")
                    st.text(response.text)
                    st.stop()

               
if st.session_state.analysis_result:

    result = st.session_state.analysis_result

    st.subheader("🧠 AI Speech Analysis")

    st.write("📝 Transcript:")
    st.info(result["transcript"])
    st.subheader("🤖 AI Communication Score")
    st.metric("Speech Quality", f"{result['ml_score']}/100")

    st.write("📊 Speech Metrics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Filler Words", result["filler_words"])
        st.metric("Clarity Score", result["clarity_score"])

    with col2:
        st.metric("Confidence Score", result["confidence_score"])
        st.metric("Sentiment", result["sentiment"])

    st.write("Confidence Level")
    st.progress(result["confidence_score"] / 100)


if st.session_state.analysis_result:

    result = st.session_state.analysis_result

    st.subheader("🧾 Speech Improvement Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🗣 Your Original Speech")
        st.info(result["transcript"])

    with col2:
        st.markdown("### ✨ Improved Version")
        st.success(result["improved_speech"])

    st.subheader("📌 Suggestions")

    for s in result["suggestions"]:
        st.write("•", s)