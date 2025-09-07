from typing import Optional
from pathlib import Path
import subprocess
import shutil
import os

# Attempt to provide two ASR backends: whisper (optional) and speech_recognition (optional)
try:
    import whisper
    _HAS_WHISPER = True
except Exception:
    _HAS_WHISPER = False

try:
    import speech_recognition as sr
    _HAS_SR = True
except Exception:
    _HAS_SR = False

from pydub import AudioSegment


def convert_to_wav(input_path: Path, out_path: Path, sample_rate: int = 16000) -> Path:
    """Convert audio to 16k mono WAV using pydub (requires ffmpeg present)."""
    audio = AudioSegment.from_file(str(input_path))
    audio = audio.set_frame_rate(sample_rate).set_channels(1)
    audio.export(str(out_path), format="wav")
    return out_path


def transcribe_with_speech_recognition(wav_path: Path) -> str:
    if not _HAS_SR:
        raise RuntimeError("speech_recognition is not installed")
    recognizer = sr.Recognizer()
    with sr.AudioFile(str(wav_path)) as source:
        audio = recognizer.record(source)
    # use Google Web Speech API (note: requires internet and is rate-limited)
    return recognizer.recognize_google(audio)


"""def transcribe_with_whisper(wav_path: Path, model_name: str = "small") -> str:
    if not _HAS_WHISPER:
        raise RuntimeError("whisper is not available")
    model = whisper.load_model(model_name)
    # whisper accepts file paths
    result = model.transcribe(str(wav_path))
    return result.get("text", "")
"""

def transcribe_audio(path: Path, backend: str = "speechrecognition", whisper_model: str = "small") -> str:
    """Convert if necessary and transcribe using the requested backend.

    backend: 'whisper' | 'speechrecognition' | 'none'
    """
    wav = path.with_suffix('.wav')
    convert_to_wav(path, wav)
    if backend == "whisper":
        return transcribe_with_whisper(wav, whisper_model)
    elif backend == "speechrecognition":
        return transcribe_with_speech_recognition(wav)
    else:
        return ""  # no transcription