from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.video import router as video_router
from api.audio import router as audio_router

app = FastAPI(
    title="Video Editor Backend",
    version="1.0.0",
    description="FastAPI backend for Electron+Vue video player/editor (FFmpeg powered)."
)

# Electron 本地请求一般不会卡跨域，但开着更稳
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(video_router, prefix="/video", tags=["video"])
app.include_router(audio_router, prefix="/audio", tags=["audio"])


@app.get("/health")
def health():
    return {"status": "ok"}
