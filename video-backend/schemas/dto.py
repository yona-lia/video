from pydantic import BaseModel, Field
from typing import Optional


class SimpleResponse(BaseModel):
    status: str
    message: str
    output: Optional[str] = None


class ConvertRequest(BaseModel):
    input: str = Field(..., description="输入文件路径（本地绝对路径）")
    output: str = Field(..., description="输出文件路径（本地绝对路径）")
    preset: str = Field("medium", description="x264 preset：ultrafast~veryslow")
    crf: int = Field(23, description="x264 CRF：18-28 常用")


class ExtractAudioRequest(BaseModel):
    input: str = Field(..., description="输入视频文件路径（本地绝对路径）")
    output: str = Field(..., description="输出音频文件路径（本地绝对路径）")
    audio_bitrate: str = Field("192k", description="音频码率，如 128k/192k/256k")


class ScreenshotRequest(BaseModel):
    input: str = Field(..., description="输入视频文件路径（本地绝对路径）")
    output: str = Field(..., description="输出图片路径（png/jpg）")
    time_seconds: float = Field(0.0, description="截图时间点（秒）")

class WatermarkRequest(BaseModel):
    input: str = Field(..., description="输入视频文件路径（本地绝对路径）")
    output: str = Field(..., description="输出视频文件路径（本地绝对路径）")

    text: str = Field("Mailtb", description="水印文字内容")
    position: str = Field("top-right", description="位置：top-left/top-right/bottom-left/bottom-right/center")

    font_size: int = Field(28, description="字号")
    font_color: str = Field("white", description="颜色：white/black/red/#RRGGBB")
    opacity: float = Field(0.6, description="透明度 0~1")

    font_file: str | None = Field(None, description="字体文件路径（Windows 可用 C:\\Windows\\Fonts\\arial.ttf）")
    margin: int = Field(18, description="边距像素")
