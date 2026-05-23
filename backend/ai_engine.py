import whisper
import nltk
from textblob import TextBlob
from .gemini_config import client

# Download NLTK tokenizer once
nltk.download("punkt")

# Load Whisper model once
model = whisper.load_model("base")

# filler words list
FILLER_WORDS = [
    "um", "uh", "like", "you know", "actually",
    "basically", "so", "i mean", "kind of", "sort of"
]


# =========================
# SPEECH IMPROVEMENT
# =========================
def improve_speech(transcript):

    prompt = f"""
Improve the following speech.

Make it:
- grammatically correct
- more fluent
- more professional
- clearer for public speaking

Speech:
{transcript}

Return only the improved version.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    improved = response.text.strip()

    return improved

# =========================
# AI SUGGESTIONS
# =========================
def generate_ai_suggestions(transcript, filler_count, clarity, confidence, sentiment):

    prompt = f"""
You are a public speaking coach.

Analyze this speech and provide 3 concise short suggestions to improve it.

Speech:
{transcript}

Metrics:
Filler words: {filler_count}
Clarity score: {clarity}
Confidence score: {confidence}
Sentiment: {sentiment}

Give actionable advice.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    suggestions_text = response.text.strip()

    suggestions = suggestions_text.split("\n")

    return suggestions
# =========================
# SPEECH TRANSCRIPTION
# =========================
def transcribe_audio(audio_path):
    result = model.transcribe(audio_path)
    return result["text"]


# =========================
# FILLER WORD COUNT
# =========================
def count_filler_words(text):

    text_lower = text.lower()

    count = 0
    for word in FILLER_WORDS:
        count += text_lower.count(word)

    return count


# =========================
# SENTIMENT ANALYSIS
# =========================
def analyze_sentiment(text):

    blob = TextBlob(text)

    polarity = blob.sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"


# =========================
# CLARITY SCORE
# =========================
def clarity_score(text):

    sentences = nltk.sent_tokenize(text)

    if len(sentences) == 0:
        return 50

    avg_length = sum(len(s.split()) for s in sentences) / len(sentences)

    score = max(50, min(100, int(100 - abs(avg_length - 15))))

    return score


# =========================
# CONFIDENCE SCORE
# =========================
def confidence_score(text, filler_count):

    words = len(text.split())

    if words == 0:
        return 50

    filler_ratio = filler_count / words

    score = int(max(40, 100 - filler_ratio * 100))

    return score


# =========================
# FEATURES FOR ML MODEL
# =========================
def extract_features(text):

    words = text.split()

    word_count = len(words)

    filler_words_list = ["um", "uh", "like", "you know", "actually", "basically"]

    filler_count = sum(text.lower().count(f) for f in filler_words_list)

    sentences = text.split(".")

    avg_sentence_length = word_count / max(len(sentences), 1)

    vocab_richness = len(set(words)) / max(word_count, 1)

    return filler_count, avg_sentence_length, vocab_richness