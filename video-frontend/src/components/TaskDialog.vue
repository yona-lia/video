<template>
  <div class="mask" @click.self="close">
    <div class="dialog neon-panel">
      <!-- 装饰性元素 -->
      <div class="panel-border-glow"></div>
      <div class="cyber-corner top-l"></div>
      <div class="cyber-corner top-r"></div>
      <div class="cyber-corner bot-l"></div>
      <div class="cyber-corner bot-r"></div>

      <div class="head">
        <div class="title">
          <span class="title-icon"></span>
          {{ titleText }}
        </div>
        <button class="close-btn" @click="close">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
        </button>
      </div>

      <div class="body scroll-styled">
        <!-- 输入路径展示 -->
        <div class="form-group">
          <div class="label">SOURCE_FILE</div>
          <div class="path-display mono ellipsis">{{ input }}</div>
        </div>

        <!-- 截图专用配置 -->
        <div class="form-group animate-in" v-if="mode === 'screenshot'">
          <div class="label">TIMESTAMP (SEC)</div>
          <div class="input-wrapper">
            <input class="cyber-input" type="number" min="0" step="0.1" v-model.number="timeSeconds" />
            <div class="hint">捕捉指定秒数的画面帧</div>
          </div>
        </div>

        <!-- 水印配置组 -->
        <template v-if="mode === 'watermark'">
          <div class="form-row">
            <div class="form-group">
              <div class="label">TEXT_CONTENT</div>
              <input class="cyber-input" v-model="watermarkText" placeholder="水印文字..." />
            </div>
            <div class="form-group">
              <div class="label">POSITION</div>
              <select class="cyber-select" v-model="watermarkPos">
                <option value="top-left">左上 TOP_L</option>
                <option value="top-right">右上 TOP_R</option>
                <option value="bottom-left">左下 BOT_L</option>
                <option value="bottom-right">右下 BOT_R</option>
                <option value="center">居中 CENTER</option>
              </select>
            </div>
          </div>

          <div class="form-row three-cols">
            <div class="form-group">
              <div class="label">SIZE</div>
              <input class="cyber-input" type="number" v-model.number="watermarkSize" />
            </div>
            <div class="form-group">
              <div class="label">COLOR</div>
              <input class="cyber-input" v-model="watermarkColor" />
            </div>
            <div class="form-group">
              <div class="label">OPACITY</div>
              <input class="cyber-input" type="number" min="0" max="1" step="0.1" v-model.number="watermarkOpacity" />
            </div>
          </div>
        </template>

        <!-- 输出格式与路径 -->
        <div class="form-row">
          <div class="form-group">
            <div class="label">EXPORT_FORMAT</div>
            <select class="cyber-select" v-model="format">
              <option v-if="mode === 'convert'" value="mp4">MP4</option>
              <option v-if="mode === 'convert'" value="mkv">MKV</option>
              <option v-if="mode === 'convert'" value="avi">AVI</option>
              <option v-if="mode === 'extract'" value="mp3">MP3</option>
              <option v-if="mode === 'extract'" value="wav">WAV</option>
              <option v-if="mode === 'extract'" value="aac">AAC</option>
              <option v-if="mode === 'screenshot'" value="png">PNG</option>
              <option v-if="mode === 'screenshot'" value="jpg">JPG</option>
              <option v-if="mode === 'watermark'" value="mp4">MP4</option>
            </select>
          </div>
          <div class="form-group">
            <div class="label">DESTINATION</div>
            <div class="out-box">
              <div class="path-display mono ellipsis" :class="{ empty: !outputPath }">
                {{ outputPath || 'WAITING_FOR_SELECTION...' }}
              </div>
              <button class="action-btn sm" @click="chooseOutput">BROWSE</button>
            </div>
          </div>
        </div>

        <!-- 状态日志 -->
        <div class="status-box" v-if="message || loading">
          <div class="status-line" :class="{ error: message.includes('失败'), success: message.includes('完成') }">
            <span class="prompt">>></span> {{ loading ? '正在调用 FFmpeg 内核进行处理...' : message }}
            <span class="cursor" v-if="loading">_</span>
          </div>
        </div>
      </div>

      <div class="foot">
        <button class="btn-cancel" @click="close">CANCEL</button>
        <button class="btn-run" :disabled="loading || !outputPath" @click="run">
          <span class="btn-glow"></span>
          <span class="btn-text">{{ loading ? 'PROCESSING...' : 'EXECUTE TASK' }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import {
  convertVideo,
  extractAudio,
  screenshot,
  watermarkVideo
} from '@/services/api'

export default {
  name: 'TaskDialog',
  props: {
    mode: { type: String, default: 'convert' },
    input: { type: String, default: '' }
  },
  data() {
    return {
      format: this.mode === 'extract'
        ? 'mp3'
        : this.mode === 'screenshot'
        ? 'png'
        : 'mp4',

      outputPath: '',
      loading: false,
      message: '',

      timeSeconds: 0.0,

      watermarkText: 'Mailtb',
      watermarkPos: 'top-right',
      watermarkSize: 28,
      watermarkColor: 'white',
      watermarkOpacity: 0.6
    }
  },
  watch: {
    mode(newMode) {
      if (newMode === 'extract') this.format = 'mp3'
      else if (newMode === 'screenshot') this.format = 'png'
      else this.format = 'mp4'

      this.outputPath = ''
      this.message = ''
      this.timeSeconds = 0
    }
  },
  computed: {
    titleText() {
      if (this.mode === 'extract') return '提取音频'
      if (this.mode === 'screenshot') return '视频截图'
      if (this.mode === 'watermark') return '添加水印'
      return '视频转码'
    }
  },
  methods: {
    close() {
      if (!this.loading) this.$emit('close')
    },

    async chooseOutput() {
      const ext = this.format
      const base = this.input ? this.input.replace(/\.[^.]+$/, '') : 'output'
      let defaultPath = `${base}.${ext}`

      if (this.mode === 'screenshot') {
        const t = String(this.timeSeconds || 0).replace('.', '_')
        defaultPath = `${base}_shot_${t}.${ext}`
      }

      const filePath = await window.electronAPI?.saveFile?.({
        title: '选择输出文件',
        defaultPath,
        filters: [{ name: 'Output', extensions: [ext] }]
      })
      if (filePath) this.outputPath = filePath
    },

    async run() {
      if (!this.outputPath) return
      this.loading = true
      this.message = '开始处理…'

      try {
        if (this.mode === 'extract') {
          await extractAudio({ input: this.input, output: this.outputPath })
        } else if (this.mode === 'screenshot') {
          await screenshot({
            input: this.input,
            output: this.outputPath,
            time_seconds: Number(this.timeSeconds || 0)
          })
        } else if (this.mode === 'watermark') {
          await watermarkVideo({
            input: this.input,
            output: this.outputPath,
            text: this.watermarkText,
            position: this.watermarkPos,
            font_size: this.watermarkSize,
            font_color: this.watermarkColor,
            opacity: this.watermarkOpacity
          })
        } else {
          await convertVideo({ input: this.input, output: this.outputPath })
        }

        this.message = '完成 ✅'
        this.$emit('done', { outputPath: this.outputPath })
      } catch (e) {
        console.error('AxiosError:', e)
        console.error('response.data:', e?.response?.data)
        const detail = e?.response?.data?.detail
        this.message = detail ? `失败 ❌：${detail}` : '失败 ❌（后端返回 400，但没有 detail）'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
/* 赛博配色定义 */
.neon-panel {
  --neon-purple: #bd34fe;
  --neon-blue: #00c6fb;
  --panel-bg: rgba(13, 15, 20, 0.95);
  --input-bg: rgba(255, 255, 255, 0.04);
  --text-dim: rgba(255, 255, 255, 0.5);
}

.mask {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(8px);
  display: grid;
  place-items: center;
  z-index: 1000;
}

.dialog {
  width: 620px;
  position: relative;
  background: var(--panel-bg);
  border-radius: 4px;
  border: 1px solid rgba(189, 52, 254, 0.3);
  overflow: hidden;
  box-shadow: 0 0 50px rgba(0, 0, 0, 0.8);
}

/* 呼吸边框光晕 */
.panel-border-glow {
  position: absolute;
  inset: 0;
  border: 1px solid var(--neon-purple);
  opacity: 0.3;
  pointer-events: none;
  animation: breathe-border 4s infinite ease-in-out;
}

@keyframes breathe-border {
  0%, 100% { opacity: 0.2; box-shadow: inset 0 0 10px rgba(189, 52, 254, 0.1); }
  50% { opacity: 0.6; box-shadow: inset 0 0 30px rgba(0, 198, 251, 0.2); border-color: var(--neon-blue); }
}

/* 电子边角 */
.cyber-corner {
  position: absolute;
  width: 15px;
  height: 15px;
  border: 2px solid var(--neon-blue);
  z-index: 5;
  pointer-events: none;
}
.top-l { top: 0; left: 0; border-right: none; border-bottom: none; }
.top-r { top: 0; right: 0; border-left: none; border-bottom: none; }
.bot-l { bottom: 0; left: 0; border-right: none; border-top: none; }
.bot-r { bottom: 0; right: 0; border-left: none; border-top: none; }

/* 头部 */
.head {
  padding: 20px 24px;
  background: rgba(255, 255, 255, 0.03);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.title {
  font-family: 'Inter', sans-serif;
  font-weight: 800;
  letter-spacing: 2px;
  color: #fff;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 16px;
  text-transform: uppercase;
}

.title-icon {
  width: 8px;
  height: 18px;
  background: linear-gradient(to bottom, var(--neon-blue), var(--neon-purple));
  box-shadow: 0 0 10px var(--neon-purple);
}

.close-btn {
  background: none;
  border: none;
  color: var(--text-dim);
  cursor: pointer;
  transition: all 0.3s;
}
.close-btn:hover { color: #fff; transform: rotate(90deg); }
.close-btn svg { width: 20px; height: 20px; }

/* 主体内容 */
.body {
  padding: 24px;
  max-height: 70vh;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group { display: flex; flex-direction: column; gap: 8px; flex: 1; }
.form-row { display: flex; gap: 16px; }
.three-cols .form-group { flex: 1; }

.label {
  font-size: 11px;
  font-weight: 700;
  color: var(--neon-blue);
  letter-spacing: 1px;
}

.path-display {
  background: var(--input-bg);
  padding: 10px 14px;
  border-radius: 6px;
  font-size: 12px;
  color: var(--text-dim);
  border: 1px solid rgba(255, 255, 255, 0.05);
}
.path-display.empty { color: #ff5f56; font-style: italic; }

.cyber-input, .cyber-select {
  background: var(--input-bg);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 6px;
  height: 40px;
  padding: 0 12px;
  color: #fff;
  font-size: 13px;
  outline: none;
  transition: all 0.3s;
}

.cyber-input:focus, .cyber-select:focus {
  border-color: var(--neon-blue);
  background: rgba(0, 198, 251, 0.05);
  box-shadow: 0 0 15px rgba(0, 198, 251, 0.1);
}

.out-box { display: flex; gap: 8px; align-items: center; }
.action-btn.sm {
  height: 40px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #fff;
  padding: 0 12px;
  font-size: 11px;
  font-weight: 700;
  border-radius: 6px;
  cursor: pointer;
}
.action-btn.sm:hover { background: var(--neon-blue); color: #000; border-color: var(--neon-blue); }

.status-box {
  background: #000;
  border: 1px solid rgba(255, 255, 255, 0.05);
  padding: 12px;
  border-radius: 4px;
}

.status-line {
  font-family: 'Consolas', monospace;
  font-size: 12px;
  color: var(--text-dim);
}
.status-line.error { color: #ff5f56; }
.status-line.success { color: #27c93f; }
.prompt { color: var(--neon-purple); margin-right: 8px; }

/* 底部按钮 */
.foot {
  padding: 20px 24px;
  display: flex;
  justify-content: flex-end;
  gap: 16px;
  background: rgba(0,0,0,0.2);
}

.btn-cancel {
  background: none;
  border: 1px solid rgba(255,255,255,0.1);
  color: var(--text-dim);
  padding: 0 24px;
  height: 44px;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 700;
  letter-spacing: 1px;
}

.btn-run {
  position: relative;
  background: linear-gradient(90deg, var(--neon-purple), var(--neon-blue));
  border: none;
  color: #fff;
  padding: 0 32px;
  height: 44px;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 800;
  letter-spacing: 1px;
  overflow: hidden;
  transition: transform 0.2s;
}

.btn-run:hover:not(:disabled) { transform: translateY(-2px); box-shadow: 0 5px 20px rgba(189, 52, 254, 0.4); }
.btn-run:disabled { opacity: 0.5; filter: grayscale(1); cursor: not-allowed; }

.btn-glow {
  position: absolute;
  top: 0; left: -100%;
  width: 100%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
  transition: 0.5s;
}
.btn-run:hover .btn-glow { left: 100%; }

/* 动画和滚动条 */
.animate-in { animation: slideUp 0.4s ease-out; }
@keyframes slideUp { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

.scroll-styled::-webkit-scrollbar { width: 4px; }
.scroll-styled::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 10px; }

.mono { font-family: 'JetBrains Mono', 'Consolas', monospace; }
.ellipsis { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
</style>