from fastapi import APIRouter, Query, Body
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.services.tts_service import generate_audio

router = APIRouter(prefix="/tts", tags=["TTS"])


class TextRequest(BaseModel):
    text: str


# ===== GET =====
@router.get("/")
def text_to_speech_get(text: str = Query(...)):

    audio_path = generate_audio(text)

    return FileResponse(
        audio_path,
        media_type="audio/mpeg",
        filename="speech.mp3"
    )


# ===== POST =====
@router.post("/")
def text_to_speech_post(data: TextRequest):

    audio_path = generate_audio(data.text)

    return FileResponse(
        audio_path,
        media_type="audio/mpeg",
        filename="speech.mp3"
    )