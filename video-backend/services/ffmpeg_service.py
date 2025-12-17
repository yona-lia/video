import os
import shutil
import subprocess
from typing import Optional

from utils.path import ensure_parent_dir, normalize_path


def ensure_tools() -> None:
    """检查系统是否安装 ffmpeg/ffprobe。"""
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("找不到 ffmpeg：请先安装 FFmpeg 并确保已加入 PATH（能在命令行执行 ffmpeg）")
    if shutil.which("ffprobe") is None:
        raise RuntimeError("找不到 ffprobe：请安装完整的 FFmpeg（包含 ffprobe）并加入 PATH")


def _run(cmd: list[str]) -> None:
    """运行命令并在失败时抛出带日志的异常。"""
    try:
        subprocess.run(cmd, capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        err = (e.stderr or "").strip() or str(e)
        raise RuntimeError(f"FFmpeg 运行失败：{err}")


# ---------- 基础功能 ----------

def convert_video(input_path: str, output_path: str, preset: str = "medium", crf: int = 23) -> None:
    """视频转码：默认 H.264 + AAC（兼容性最好）"""
    inp = normalize_path(input_path)
    out = normalize_path(output_path)
    ensure_parent_dir(out)

    cmd = [
        "ffmpeg", "-y",
        "-i", inp,
        "-c:v", "libx264",
        "-preset", preset,
        "-crf", str(crf),
        "-c:a", "aac",
        "-b:a", "192k",
        out
    ]
    _run(cmd)


def extract_audio(input_path: str, output_path: str, audio_bitrate: str = "192k") -> None:
    """从视频提取音频（默认 AAC；mp3 用 libmp3lame）"""
    inp = normalize_path(input_path)
    out = normalize_path(output_path)
    ensure_parent_dir(out)

    out_lower = out.lower()
    if out_lower.endswith(".mp3"):
        cmd = ["ffmpeg", "-y", "-i", inp, "-vn", "-c:a", "libmp3lame", "-b:a", audio_bitrate, out]
    else:
        cmd = ["ffmpeg", "-y", "-i", inp, "-vn", "-c:a", "aac", "-b:a", audio_bitrate, out]

    _run(cmd)


def convert_audio(input_path: str, output_path: str) -> None:
    """音频格式转换"""
    inp = normalize_path(input_path)
    out = normalize_path(output_path)
    ensure_parent_dir(out)

    out_lower = out.lower()
    if out_lower.endswith(".mp3"):
        codec = ["-c:a", "libmp3lame", "-b:a", "192k"]
    elif out_lower.endswith(".wav"):
        codec = ["-c:a", "pcm_s16le"]
    else:
        codec = ["-c:a", "aac", "-b:a", "192k"]

    cmd = ["ffmpeg", "-y", "-i", inp, *codec, out]
    _run(cmd)


def screenshot_video(input_path: str, output_path: str, time_seconds: float = 0.0) -> None:
    """视频截图：在指定秒数截一帧"""
    inp = normalize_path(input_path)
    out = normalize_path(output_path)
    ensure_parent_dir(out)

    cmd = [
        "ffmpeg", "-y",
        "-i", inp,
        "-ss", str(max(0.0, float(time_seconds))),
        "-frames:v", "1",
        out
    ]
    _run(cmd)


# ---------- 水印功能（文字） ----------

def _escape_drawtext_text(s: str) -> str:
    # drawtext 文本转义：\  :  '  都要处理
    return (s or "").replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def add_text_watermark(
    input_path: str,
    output_path: str,
    text: str,
    position: str = "top-right",
    font_size: int = 28,
    font_color: str = "white",
    opacity: float = 0.6,
    font_file: Optional[str] = None,
    margin: int = 18,
) -> None:
    inp = normalize_path(input_path)
    out = normalize_path(output_path)
    ensure_parent_dir(out)

    if not font_file:
        candidate = r"C:\Windows\Fonts\arial.ttf"
        if os.path.exists(candidate):
            font_file = candidate

    m = str(int(margin))
    pos_map = {
        "top-left": (m, m),
        "top-right": (f"w-tw-{m}", m),
        "bottom-left": (m, f"h-th-{m}"),
        "bottom-right": (f"w-tw-{m}", f"h-th-{m}"),
        "center": ("(w-tw)/2", "(h-th)/2"),
    }
    x, y = pos_map.get(position, pos_map["top-right"])

    safe_text = _escape_drawtext_text(text)
    a = max(0.0, min(1.0, float(opacity)))
    color_with_alpha = f"{font_color}@{a}"

    params = [
        f"text='{safe_text}'",
        f"x={x}",
        f"y={y}",
        f"fontsize={int(font_size)}",
        f"fontcolor={color_with_alpha}",
    ]

    if font_file and os.path.exists(font_file):
        ff = normalize_path(font_file).replace("\\", "/")
        ff = ff.replace(":", "\\:")  # ✅ 关键修复点
        params.insert(0, f"fontfile='{ff}'")

    vf = "drawtext=" + ":".join(params)

    cmd = [
        "ffmpeg", "-y",
        "-i", inp,
        "-vf", vf,
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "23",
        "-c:a", "copy",
        out
    ]
    _run(cmd)
