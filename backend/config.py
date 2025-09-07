from pathlib import Path
import os
from dotenv import load_dotenv

# load .env (if present in our project else use default to load config from predefine )
load_dotenv(dotenv_path=".env")

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "ResumeProject")
    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))
    UPLOAD_DIR: Path = Path(os.getenv("UPLOAD_DIR", "uploads"))
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "20"))
    ASR_BACKEND: str = os.getenv("ASR_BACKEND", "speechrecognition")
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "small")
    DESCRIPTION: str = os.getenv("DESCRIPTION", "API to generate cool stories")

# create a single settings instance (other modules import this)
settings = Settings()