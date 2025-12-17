import json
import shutil
import subprocess
from typing import Any, Dict

from utils.path import normalize_path


def ffprobe_json(path: str) -> Dict[str, Any]:
    """
    使用 ffprobe 获取媒体信息（时长、码率、分辨率等）。
    """
    if shutil.which("ffprobe") is None:
        raise RuntimeError("找不到 ffprobe，请安装 FFmpeg 并加入 PATH")

    p = normalize_path(path)

    cmd = [
        "ffprobe",
        "-v", "error",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        p
    ]

    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return json.loads(res.stdout)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"ffprobe 失败：{e.stderr.strip() if e.stderr else str(e)}")
    except json.JSONDecodeError:
        raise RuntimeError("ffprobe 输出解析失败（非 JSON）")


def get_basic_info(path: str) -> dict:
    """
    返回常用字段：duration, bitrate, width, height
    """
    data = ffprobe_json(path)
    fmt = data.get("format", {})
    streams = data.get("streams", [])

    duration = float(fmt.get("duration", 0) or 0)
    bitrate = int(fmt.get("bit_rate", 0) or 0)

    width = height = 0
    for s in streams:
        if s.get("codec_type") == "video":
            width = int(s.get("width", 0) or 0)
            height = int(s.get("height", 0) or 0)
            break

    return {
        "duration": duration,
        "bitrate": bitrate,
        "width": width,
        "height": height
    }
