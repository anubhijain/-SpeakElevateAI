from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 🔴 Replace YOUR_PASSWORD with your MySQL password
DATABASE_URL = "mysql+pymysql://root:anubhi09@localhost/speakelevate"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()
