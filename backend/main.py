import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.storyroutes import streamaudio, resumeupload
from .config import settings

app = FastAPI(
    title="Resume_project_analyzer",
    description="api to generate cool stories",
    version="0.1.0",
    docs_url="/docs",
    #redoc_url="/redoc",
)

# CORS(cross-origin resourse sharing which adjust origins in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"], # Get, Post,Put,Delete
    allow_headers=["*"],
)

app.include_router(streamaudio.router, prefix="/upload", tags=["upload"])
# WebSocket route (not prefixed):
app.include_router(resumeupload.router, tags=["ws"])


@app.get("/health") #just checking or testing the server status
async def health():
    return {"status": "ok", "upload_dir": str(settings.UPLOAD_DIR)}


if __name__ == "__main__":
    uvicorn.run("backend.main:app", host=settings.HOST, port=settings.PORT, reload=True)