from gtts import gTTS
import uuid
import os

OUTPUT_DIR = "audio/tts"


def generate_audio(text: str):

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    filename = f"{uuid.uuid4()}.mp3"
    file_path = os.path.join(OUTPUT_DIR, filename)

    try:
        tts = gTTS(text=text, lang="en")
        tts.save(file_path)
    except Exception as e:
        raise Exception(f"TTS error: {str(e)}")

    return file_path