import os
import aiofiles
from pathlib import Path
from fastapi import UploadFile
from typing import Tuple

async def save_upload(file: UploadFile, dest_folder: Path) -> Path:
    dest_folder.mkdir(parents=True, exist_ok=True)
    filename = Path(file.filename).name
    dest = dest_folder / filename
    # stream write to disk
    async with aiofiles.open(dest, "wb") as out:
        while True:
            chunk = await file.read(1024 * 1024)  # 1MB
            if not chunk:
                break
            await out.write(chunk)
    return dest


def sanitize_filename(name: str) -> str:
    # basic sanitizer; extend as needed
    return "".join(c for c in name if c.isalnum() or c in (".", "-", "_"))


def size_within_limit(path, max_mb: int) -> bool:
    return (path.stat().st_size / (1024*1024)) <= max_mb