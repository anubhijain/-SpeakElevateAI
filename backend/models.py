from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.sql import func
from .database import Base
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

class SpeechAnalysis(Base):
    __tablename__ = "speech_analysis"

    id = Column(Integer, primary_key=True, index=True)

    user_email = Column(String(255))

    transcript = Column(Text)

    filler_words = Column(Integer)

    clarity_score = Column(Integer)

    confidence_score = Column(Integer)

    sentiment = Column(String(50))

    created_at = Column(DateTime, default=datetime.utcnow)