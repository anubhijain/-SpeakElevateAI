import streamlit as st
import pandas as pd
import requests

st.title("📊 SpeakElevate Dashboard")

if "token" not in st.session_state or not st.session_state.token:
    st.warning("Please login first.")
    st.stop()

st.write("Welcome to your dashboard.")

response = requests.get(
    "http://127.0.0.1:8000/speech-history",
    headers={"Authorization": f"Bearer {st.session_state.token}"}
)

data = response.json()

# Convert API response to DataFrame
df = pd.DataFrame(data)

# Check if history exists
if df.empty:
    st.info("No speech history available yet.")
    st.stop()

# Latest and previous records
latest = df.iloc[-1]
previous = df.iloc[-2] if len(df) > 1 else None

latest_score = latest["confidence_score"]

if previous is not None:
    improvement = latest_score - previous["confidence_score"]
else:
    improvement = 0

# Show metric
st.metric(
    "Latest Confidence Score",
    latest_score,
    f"{improvement} improvement"
)

# Speech history table
st.subheader("Speech History")

st.dataframe(
    df[[
        "created_at",
        "confidence_score",
        "clarity_score",
        "filler_words"
    ]]
)