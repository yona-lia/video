# 🎬 Desktop Video Player & Processor

基于 Electron + Vue3 + FastAPI + FFmpeg 的桌面端视频播放与处理系统
支持视频播放、转码、截图、音频提取及文字水印等功能

## 📌 项目简介

本项目实现了一套桌面端视频播放与音视频处理系统，采用前后端分离架构。
前端基于 Vue3 构建用户界面，并通过 Electron 封装为桌面应用；后端基于 FastAPI，统一封装 FFmpeg 能力，对外提供视频与音频处理接口。

该项目主要用于课程实验 / 课程设计，同时具备一定工程实践价值。
```
🧱 项目整体架构
├── video-frontend/        # 前端 + Electron（桌面应用壳）
│   ├── src/
│   ├── public/
│   └── README.md          # 前端详细说明
│
├── video-backend/         # 后端服务（FastAPI + FFmpeg）
│   ├── api/
│   ├── services/
│   ├── utils/
│   └── README.md          # 后端详细说明
│
└── README.md              # 项目总说明（当前文件）
```
## 架构说明

Electron：提供桌面应用运行环境，负责窗口管理、本地资源访问

Vue3：实现视频播放界面与用户交互逻辑

FastAPI：提供统一的音视频处理接口

FFmpeg：完成视频转码、截图、水印、音频处理等核心功能

前后端通过 HTTP API 通信，结构清晰、解耦良好。

## ⚙️ 运行环境要求
通用环境

Node.js ≥ 16

Python ≥ 3.9

FFmpeg（需加入系统 PATH，可在命令行直接执行 ffmpeg）

## ▶️ 如何运行项目

1️⃣ 启动后端服务
具体看后端readme
后端默认监听：
http://127.0.0.1:8000

2️⃣ 启动前端（Electron 桌面应用）
j具体看前端readme

📦 打包桌面应用（可选）
cd video-frontend
npm run electron:build

生成可安装的桌面应用程序（如 .exe）。

## ✨ 项目主要功能

🎥 本地视频播放（HTML5 Video）

⏯ 播放控制（暂停、进度、倍速、音量）

🖼 视频截图（指定时间点）

🔄 视频格式转换（H.264 / AAC）

🎵 音频提取与转换

🏷 视频文字水印（支持位置、透明度等参数）

## 📄 说明

各子模块的详细设计与实现说明请查看对应目录下的 README.md

本 README 仅用于说明项目整体结构与运行方式

## 📚 适用场景

数字音视频技术课程实验

桌面应用开发课程设计

Electron + FFmpeg 学习示例

## 📝 License

仅用于学习与教学目的。
