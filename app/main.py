from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.api.tts import router as tts_router
from app.api.pronunciation import router as pronunciation_router

# ===== Create FastAPI app =====

app = FastAPI(
    title="English Pronunciation API",
    description="API for Text-to-Speech and English Pronunciation Scoring",
    version="1.0.0"
)

# ===== Ensure audio folders exist =====

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "audio"

(AUDIO_DIR / "tts").mkdir(parents=True, exist_ok=True)
(AUDIO_DIR / "uploads").mkdir(parents=True, exist_ok=True)

# ===== Static files for audio =====

app.mount("/audio", StaticFiles(directory=str(AUDIO_DIR)), name="audio")

# ===== Routers =====

app.include_router(tts_router)
app.include_router(pronunciation_router)

# ===== Root endpoint =====

@app.get("/")
def root():
    return {
        "message": "English Pronunciation API is running",
        "docs": "/docs",
        "endpoints": {
            "TTS": "/tts",
            "Pronunciation Score": "/pronunciation/score"
        }
    }