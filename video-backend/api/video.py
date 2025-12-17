from fastapi import APIRouter, HTTPException

from schemas.dto import ConvertRequest, ScreenshotRequest, WatermarkRequest, SimpleResponse
from services.ffmpeg_service import (
    ensure_tools,
    convert_video,
    screenshot_video,
    add_text_watermark,
)

router = APIRouter()


@router.post("/convert", response_model=SimpleResponse)
def api_convert_video(req: ConvertRequest):
    """视频格式转换：input -> output"""
    try:
        ensure_tools()
        convert_video(req.input, req.output, preset=req.preset, crf=req.crf)
        return SimpleResponse(status="success", message="视频转码完成", output=req.output)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/screenshot", response_model=SimpleResponse)
def api_screenshot(req: ScreenshotRequest):
    """视频截图：在 time_seconds 处截一张图"""
    try:
        ensure_tools()
        screenshot_video(req.input, req.output, time_seconds=req.time_seconds)
        return SimpleResponse(status="success", message="截图完成", output=req.output)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/watermark", response_model=SimpleResponse)
def api_watermark(req: WatermarkRequest):
    """添加文字水印（drawtext）"""
    try:
        ensure_tools()
        add_text_watermark(
            req.input,
            req.output,
            text=req.text,
            position=req.position,
            font_size=req.font_size,
            font_color=req.font_color,
            opacity=req.opacity,
            font_file=req.font_file,
            margin=req.margin,
        )
        return SimpleResponse(status="success", message="水印添加完成", output=req.output)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
