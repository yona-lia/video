# Video Editor Backend (FastAPI + FFmpeg)

## 1. 环境要求
- Python 3.9+
- 已安装 FFmpeg，并确保命令可用：
  - `ffmpeg -version`
  - `ffprobe -version`

## 2. 创建虚拟环境
```bash
cd backend
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS/Linux
# source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
