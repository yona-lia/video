<template>
  <div class="card neon-card">
    <div class="card-header">
      <div class="header-left">
        <span class="icon-tool"></span>
        <span class="title">TOOLBOX</span>
      </div>
      <div class="status-dot" :class="{ active: !disabled }"></div>
    </div>

    <div class="grid-container">
      <button class="tool-btn" :disabled="disabled" @click="$emit('screenshot')">
        <div class="btn-bg"></div>
        <div class="btn-content">
          <div class="icon-glow">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path><circle cx="12" cy="13" r="4"></circle></svg>
          </div>
          <span class="btn-text">截图快照</span>
        </div>
      </button>

      <button class="tool-btn" :disabled="disabled" @click="$emit('convert')">
        <div class="btn-bg"></div>
        <div class="btn-content">
          <div class="icon-glow">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"></rect><line x1="7" y1="2" x2="7" y2="22"></line><line x1="17" y1="2" x2="17" y2="22"></line><line x1="2" y1="12" x2="22" y2="12"></line><line x1="2" y1="7" x2="7" y2="7"></line><line x1="2" y1="17" x2="7" y2="17"></line><line x1="17" y1="17" x2="22" y2="17"></line><line x1="17" y1="7" x2="22" y2="7"></line></svg>
          </div>
          <span class="btn-text">格式转码</span>
        </div>
      </button>

      <button class="tool-btn" :disabled="disabled" @click="$emit('extract')">
        <div class="btn-bg"></div>
        <div class="btn-content">
          <div class="icon-glow">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l12-2v13"></path><circle cx="6" cy="18" r="3"></circle><circle cx="18" cy="16" r="3"></circle></svg>
          </div>
          <span class="btn-text">提取音频</span>
        </div>
      </button>

      <button class="tool-btn" :disabled="disabled" @click="$emit('watermark')">
        <div class="btn-bg"></div>
        <div class="btn-content">
          <div class="icon-glow">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"></path><line x1="7" y1="7" x2="7.01" y2="7"></line></svg>
          </div>
          <span class="btn-text">添加水印</span>
        </div>
      </button>
    </div>

    <div class="terminal-tip">
      <div class="terminal-header">
        <span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span>
        <span class="term-title">BACKEND_API</span>
      </div>
      <div class="terminal-body">
        <span class="prompt">$</span> core system ready...<br/>
        <span class="prompt">$</span> python-ffmpeg worker: <span :class="disabled ? 'status-off' : 'status-on'">{{ disabled ? 'IDLE' : 'ONLINE' }}</span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ToolPanel',
  props: {
    disabled: { type: Boolean, default: false }
  }
}
</script>

<style scoped>
/* 变量定义 */
.neon-card {
  --neon-purple: #bd34fe;
  --neon-blue: #00c6fb;
  --bg-dark: rgba(20, 20, 25, 0.6);
  --border-color: rgba(255, 255, 255, 0.08);
  
  display: flex;
  flex-direction: column;
  gap: 16px;
  padding: 0; /* 内部布局自己控制 padding */
  border-radius: 16px;
  background: var(--bg-dark);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border-color);
  overflow: hidden;
  
  /* 呼吸光晕动画 - 复用之前的逻辑 */
  animation: border-breathe 4s infinite ease-in-out;
}

@keyframes border-breathe {
  0%, 100% {
    box-shadow: 0 0 15px rgba(189, 52, 254, 0.1);
    border-color: rgba(255, 255, 255, 0.08);
  }
  50% {
    box-shadow: 0 0 25px rgba(0, 198, 251, 0.2); /* 稍微换个色调 */
    border-color: rgba(0, 198, 251, 0.3);
  }
}

/* --- Header --- */
.card-header {
  padding: 16px 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border-color);
  background: rgba(255,255,255,0.02);
}

.header-left { display: flex; align-items: center; gap: 8px; }

.icon-tool {
  width: 14px;
  height: 14px;
  background: var(--neon-blue);
  clip-path: polygon(50% 0%, 100% 50%, 50% 100%, 0% 50%); /* 菱形 */
  box-shadow: 0 0 8px var(--neon-blue);
}

.title {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 1px;
  color: #fff;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #444;
  box-shadow: inset 0 0 2px #000;
  transition: all 0.3s;
}
.status-dot.active {
  background: #0f0;
  box-shadow: 0 0 8px #0f0;
}

/* --- Grid Buttons --- */
.grid-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  padding: 0 16px;
}

.tool-btn {
  position: relative;
  height: 80px; /* 稍微高一点 */
  border-radius: 12px;
  border: none;
  background: transparent;
  cursor: pointer;
  overflow: hidden;
  padding: 2px; /* For border simulation */
  transition: transform 0.2s;
}

/* 按钮背景层 */
.btn-bg {
  position: absolute;
  inset: 0;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 12px;
  transition: all 0.3s ease;
}

/* 内容层 */
.btn-content {
  position: relative;
  z-index: 2;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: rgba(255,255,255,0.7);
}

.icon-glow {
  width: 28px;
  height: 28px;
  transition: all 0.3s ease;
}
.icon-glow svg { width: 100%; height: 100%; }

.btn-text { font-size: 12px; font-weight: 600; letter-spacing: 0.5px; }

/* 交互状态 */
.tool-btn:hover:not(:disabled) { transform: translateY(-2px); }

.tool-btn:hover:not(:disabled) .btn-bg {
  background: linear-gradient(135deg, rgba(189, 52, 254, 0.1), rgba(0, 198, 251, 0.1));
  border-color: var(--neon-blue);
  box-shadow: 0 0 15px rgba(0, 198, 251, 0.2);
}

.tool-btn:hover:not(:disabled) .icon-glow {
  color: #fff;
  filter: drop-shadow(0 0 6px var(--neon-purple));
  transform: scale(1.1);
}

.tool-btn:active:not(:disabled) { transform: translateY(0); }

.tool-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
  filter: grayscale(1);
}

/* --- Terminal Tip Section --- */
.terminal-tip {
  margin: 0 16px 16px 16px;
  background: rgba(0, 0, 0, 0.4);
  border-radius: 8px;
  border: 1px solid rgba(255,255,255,0.05);
  font-family: 'Consolas', 'Monaco', monospace;
  overflow: hidden;
}

.terminal-header {
  background: rgba(255,255,255,0.05);
  padding: 6px 10px;
  display: flex;
  align-items: center;
  gap: 6px;
  border-bottom: 1px solid rgba(255,255,255,0.05);
}

.dot { width: 8px; height: 8px; border-radius: 50%; }
.red { background: #ff5f56; }
.yellow { background: #ffbd2e; }
.green { background: #27c93f; }

.term-title {
  font-size: 10px;
  color: rgba(255,255,255,0.4);
  margin-left: auto;
}

.terminal-body {
  padding: 10px;
  font-size: 11px;
  color: rgba(255,255,255,0.6);
  line-height: 1.6;
}

.prompt { color: var(--neon-blue); margin-right: 6px; }
.status-on { color: #27c93f; text-shadow: 0 0 5px rgba(39, 201, 63, 0.5); }
.status-off { color: #555; }
</style>