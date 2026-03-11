import os
import librosa
import soundfile as sf


def save_audio(data, path):
    with open(path, 'wb') as f:
        f.write(data)


def save_uploaded_audio(upload_file, path):
    with open(path, "wb") as buffer:
        buffer.write(upload_file.file.read())


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def load_audio_16k(path):
    audio, sr = librosa.load(path, sr=16000)
    return audio


def convert_to_wav16k(input_path, output_path):
    audio, sr = librosa.load(input_path, sr=16000)
    sf.write(output_path, audio, 16000)