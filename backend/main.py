from fastapi import FastAPI
from .database import engine
from .models import Base
from . import models
from .routes import router

models.Base.metadata.create_all(bind=engine)
  
app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "SpeakElevate AI Backend Running 🚀"}

#run: uvicorn backend.main:app --reload,,FastAPI is an ASGI (asynchronous server gateway interface) application framework, but it requires an ASGI server like Uvicorn to handle incoming HTTP requests and serve responses. Uvicorn runs the application and listens on a specific port.