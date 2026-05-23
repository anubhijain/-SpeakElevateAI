import os
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
import random
from fastapi import UploadFile, File
import shutil
import uuid
from .models import SpeechAnalysis
import joblib
from .ai_engine import extract_features, generate_ai_suggestions
from .ai_engine import improve_speech
from .gemini_config import client

model_path = os.path.join(os.path.dirname(__file__), "ml_models/speech_score_model.pkl")
ml_model = joblib.load(model_path)

from .ai_engine import (
    transcribe_audio,
    count_filler_words,
    analyze_sentiment,
    clarity_score,
    confidence_score
)

from .database import SessionLocal
from .models import User
from .schemas import UserCreate
from .auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)

router = APIRouter()

# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# AI Topic Generator
@router.get("/generate-topic")
def generate_topic():

    prompt = """
Generate ONE random public speaking topic.

Topics should come from domains like:
technology, education, leadership, psychology,
business, environment, philosophy, social issues.

Return only the topic sentence.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        topic = response.text.strip()
    except Exception as e:
        print(f"Gemini API error: {e}")
        fallback_topics = [
            "The impact of artificial intelligence on modern education.",
            "How remote work is changing corporate leadership.",
            "The importance of mental health awareness in the workplace.",
            "Strategies for effective communication in a digital world.",
            "The role of renewable energy in combating climate change.",
            "How social media affects human relationships and self-esteem.",
            "The psychology behind decision making.",
            "The future of space exploration and its impact on society."
        ]
        topic = random.choice(fallback_topics)

    return {"topic": topic}

# Signup
@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        password_hash=hashed_pw
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}


# Login
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(User.email == form_data.username).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token = create_access_token(data={"sub": user.email})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Protected Route
@router.get("/profile")
def get_profile(current_user: User = Depends(get_current_user)):

    return {
        "message": "Access granted",
        "user": current_user.email
    }

@router.post("/analyze-speech")
async def analyze_speech(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    import tempfile
    import os

    # Create temporary audio file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp_audio:

        shutil.copyfileobj(file.file, temp_audio)

        audio_path = temp_audio.name

    try:

        # Step 1 — Speech to text
        transcript = transcribe_audio(audio_path)

        # Step 2 — NLP analysis
        filler_count = count_filler_words(transcript)

        sentiment = analyze_sentiment(transcript)

        clarity = clarity_score(transcript)

        confidence = confidence_score(transcript, filler_count)

        # Step 3 — AI improvement
        improved_text = improve_speech(transcript)

        # Step 4 — AI suggestions
        suggestions = generate_ai_suggestions(
            transcript,
            filler_count,
            clarity,
            confidence,
            sentiment
        )

        # Step 5 — ML feature extraction
        filler_count_ml, avg_sentence_length, vocab_richness = extract_features(transcript)

        features = [[
            filler_count_ml,
            avg_sentence_length,
            vocab_richness
        ]]

        ml_score = ml_model.predict(features)[0]

        # Save to DB
        speech_record = SpeechAnalysis(
            user_email=current_user.email,
            transcript=transcript,
            filler_words=filler_count,
            clarity_score=clarity,
            confidence_score=confidence,
            sentiment=sentiment
        )

        db.add(speech_record)
        db.commit()
        db.refresh(speech_record)

        # Return response
        return {
            "transcript": transcript,
            "improved_speech": improved_text,
            "suggestions": suggestions,
            "filler_words": filler_count,
            "sentiment": sentiment,
            "clarity_score": clarity,
            "confidence_score": confidence,
            "ml_score": float(ml_score),
            "record_id": speech_record.id
        }

    finally:

        # Always delete temp file
        if os.path.exists(audio_path):
            os.remove(audio_path)
            
@router.get("/speech-history")
def speech_history(current_user: User = Depends(get_current_user),
                   db: Session = Depends(get_db)):

    records = db.query(SpeechAnalysis).filter(
        SpeechAnalysis.user_email == current_user.email
    ).all()

    return records