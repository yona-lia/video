from fastapi import APIRouter, HTTPException
from schemas.dto import ExtractAudioRequest, ConvertRequest, SimpleResponse
from services.ffmpeg_service import (
    ensure_tools,
    extract_audio,
    convert_audio
)

router = APIRouter()


@router.post("/extract", response_model=SimpleResponse)
def api_extract_audio(req: ExtractAudioRequest):
    """
    从视频中提取音频：input(video) -> output(audio)
    """
    try:
        ensure_tools()
        extract_audio(req.input, req.output, audio_bitrate=req.audio_bitrate)
        return SimpleResponse(status="success", message="音频提取完成", output=req.output)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/convert", response_model=SimpleResponse)
def api_convert_audio(req: ConvertRequest):
    """
    音频格式转换：input(audio) -> output(audio)
    """
    try:
        ensure_tools()
        convert_audio(req.input, req.output)
        return SimpleResponse(status="success", message="音频转码完成", output=req.output)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
