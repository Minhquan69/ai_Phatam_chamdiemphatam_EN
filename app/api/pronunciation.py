from fastapi import APIRouter, UploadFile, File, Form
import os

from app.services.pronunciation_service import score_pronunciation
from app.utils.audio_utils import save_uploaded_audio, ensure_dir

router = APIRouter(prefix="/pronunciation", tags=["Pronunciation"])

UPLOAD_DIR = "audio/uploads"
ensure_dir(UPLOAD_DIR)


@router.post("/score")
async def pronunciation_score(
        audio: UploadFile = File(...),
        text: str = Form(...)
):

    file_path = os.path.join(UPLOAD_DIR, audio.filename)

    save_uploaded_audio(audio, file_path)

    result = score_pronunciation(file_path, text)

    return result