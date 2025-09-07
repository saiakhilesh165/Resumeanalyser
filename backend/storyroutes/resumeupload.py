import uuid
from http.cookiejar import Cookie

import Optional
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from ..config import settings
from ..utils import save_upload, sanitize_filename, size_within_limit
from ..asr import transcribe_audio
import PyPDF2
import docx
import aiofiles

router = APIRouter()

"""def get_session_id(session_id: Optional[str] = Cookie(None)):
    if not session_id:
        session_id = str(uuid.uuid4())
    return session_id
"""
@router.post("/resume")
async def upload_resume(file: UploadFile = File(...)):
    # basic validation
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename")

    filename = sanitize_filename(file.filename)
    upload_path = await save_upload(file, settings.UPLOAD_DIR)

    if not size_within_limit(upload_path, settings.MAX_UPLOAD_SIZE_MB):
        raise HTTPException(status_code=413, detail="File too large")

    text = ""
    try:
        name = upload_path.name.lower()
        if name.endswith('.pdf'):
            with open(upload_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                pages = [p.extract_text() or "" for p in reader.pages]
                text = "\n".join(pages)
        elif name.endswith('.docx'):
            doc = docx.Document(upload_path)
            text = "\n".join(p.text for p in doc.paragraphs)
        elif name.endswith('.txt'):
            async with aiofiles.open(upload_path, 'r', encoding='utf8', errors='ignore') as fh:
                text = await fh.read()
        else:
            # unsupported type — return saved path and mimetype
            return {"filename": upload_path.name, "message": "Saved (no extractor for this type)", "path": str(upload_path)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to extract text: {e}")

    return {"filename": upload_path.name, "text_snippet": text[:4000], "full_text_length": len(text)}


@router.post("/audio")
async def upload_audio(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename")
    upload_path = await save_upload(file, settings.UPLOAD_DIR)
    if not size_within_limit(upload_path, settings.MAX_UPLOAD_SIZE_MB):
        raise HTTPException(status_code=413, detail="File too large")

    # try to transcribe
    try:
        transcript = transcribe_audio(upload_path, backend=settings.ASR_BACKEND, whisper_model=settings.WHISPER_MODEL)
    except Exception as e:
        # don't crash: return saved path and error message
        return {"filename": upload_path.name, "message": "Saved (transcription failed)", "error": str(e), "path": str(upload_path)}

    return {"filename": upload_path.name, "transcript": transcript}