import os
from pathlib import Path


def normalize_path(p: str) -> str:
    """
    统一处理路径：去掉 file:// 前缀，转换为系统路径字符串
    """
    if not p:
        raise ValueError("路径为空")
    if p.startswith("file://"):
        p = p.replace("file://", "", 1)
    return str(Path(p))


def ensure_parent_dir(file_path: str) -> None:
    """
    确保输出文件所在目录存在
    """
    parent = Path(file_path).parent
    parent.mkdir(parents=True, exist_ok=True)
