import os
import re
from pathlib import Path
from difflib import SequenceMatcher

# =================================
# PROJECT PATH
# =================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

HF_DIR = MODEL_DIR / "huggingface"
NLTK_DIR = MODEL_DIR / "nltk"

os.makedirs(HF_DIR, exist_ok=True)
os.makedirs(NLTK_DIR, exist_ok=True)

# =================================
# CACHE LOCATION
# =================================

os.environ["HF_HOME"] = str(HF_DIR)
os.environ["TRANSFORMERS_CACHE"] = str(HF_DIR)

# =================================
# NLTK SETUP
# =================================

import nltk

nltk.data.path.append(str(NLTK_DIR))

def ensure_nltk():

    resources = [
        "averaged_perceptron_tagger_eng",
        "punkt"
    ]

    for r in resources:

        try:
            nltk.data.find(f"taggers/{r}")
        except LookupError:
            nltk.download(r, download_dir=str(NLTK_DIR))

ensure_nltk()

# =================================
# IMPORT LIBRARIES
# =================================

import torch
import librosa
import numpy as np

from transformers import Wav2Vec2Processor, Wav2Vec2ForCTC
from g2p_en import G2p
from gtts import gTTS

# =================================
# LOAD MODEL
# =================================

processor = Wav2Vec2Processor.from_pretrained(
    "facebook/wav2vec2-base-960h",
    cache_dir=str(HF_DIR)
)

model = Wav2Vec2ForCTC.from_pretrained(
    "facebook/wav2vec2-base-960h",
    cache_dir=str(HF_DIR)
)

g2p = G2p()

# =================================
# TEXT NORMALIZATION
# =================================

def normalize_text(text):

    text = text.lower()

    # remove punctuation
    text = re.sub(r"[^\w\s]", "", text)

    # remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()

# =================================
# UTILS
# =================================

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def text_to_phonemes(text):

    phonemes = g2p(text)

    return [p for p in phonemes if p != " "]

# =================================
# CREATE REFERENCE AUDIO
# =================================

def generate_reference_audio(text):

    ref_dir = BASE_DIR / "audio" / "reference"

    os.makedirs(ref_dir, exist_ok=True)

    filename = text.replace(" ", "_") + ".mp3"

    path = ref_dir / filename

    if not path.exists():

        tts = gTTS(text=text, lang="en")

        tts.save(path)

    return str(path)

# =================================
# AUDIO EMBEDDING
# =================================

def extract_embedding(audio_path):

    speech, sr = librosa.load(audio_path, sr=16000)

    input_values = processor(
        speech,
        return_tensors="pt",
        sampling_rate=16000
    ).input_values

    with torch.no_grad():

        hidden_states = model.wav2vec2(
            input_values
        ).last_hidden_state

    embedding = torch.mean(hidden_states, dim=1).squeeze().numpy()

    return embedding

# =================================
# MAIN FUNCTION
# =================================

def score_pronunciation(audio_path, target_text):

    # normalize target text
    target_text = normalize_text(target_text)

    # generate reference audio
    ref_audio = generate_reference_audio(target_text)

    # =================================
    # ASR prediction
    # =================================

    speech, sr = librosa.load(audio_path, sr=16000)

    input_values = processor(
        speech,
        return_tensors="pt",
        sampling_rate=16000
    ).input_values

    with torch.no_grad():

        logits = model(input_values).logits

    pred_ids = torch.argmax(logits, dim=-1)

    prediction = processor.decode(pred_ids[0])

    prediction = normalize_text(prediction)

    # =================================
    # SENTENCE SCORE
    # =================================

    sentence_score = similarity(target_text, prediction) * 100

    # =================================
    # WORD SCORE
    # =================================

    target_words = target_text.split()
    pred_words = prediction.split()

    scores = []

    for i, w in enumerate(target_words):

        if i < len(pred_words):

            score = similarity(w, pred_words[i]) * 100

        else:

            score = 0

        scores.append(score)

    word_score = sum(scores) / len(scores)

    # =================================
    # PHONEME SCORE
    # =================================

    target_ph = text_to_phonemes(target_text)
    pred_ph = text_to_phonemes(prediction)

    scores = []

    for i, ph in enumerate(target_ph):

        if i < len(pred_ph):

            score = similarity(ph, pred_ph[i]) * 100

        else:

            score = 0

        scores.append(score)

    phoneme_score = sum(scores) / len(scores)

    # =================================
    # AUDIO SIMILARITY
    # =================================

    emb_user = extract_embedding(audio_path)
    emb_ref = extract_embedding(ref_audio)

    audio_sim = cosine_similarity(emb_user, emb_ref)

    audio_score = max(0, audio_sim) * 100

    # =================================
    # FINAL SCORE
    # =================================

    final_score = (
        0.5 * audio_score +
        0.3 * phoneme_score +
        0.2 * word_score
    )

    # penalty nếu text sai nhiều
    if sentence_score < 30:

        final_score *= 0.4

    # =================================
    # RETURN RESULT
    # =================================

    return {

        "target": target_text,
        "prediction": prediction,

        "audio_score": float(round(audio_score, 2)),
        "sentence_score": float(round(sentence_score, 2)),
        "word_score": float(round(word_score, 2)),
        "phoneme_score": float(round(phoneme_score, 2)),

        "final_score": float(round(final_score, 2))
    }