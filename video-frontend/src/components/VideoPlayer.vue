<template>
  <div class="player-wrapper">
    <!-- 装饰性边角 (Viewfinder Corners) -->
    <div class="corner top-left"></div>
    <div class="corner top-right"></div>
    <div class="corner bottom-left"></div>
    <div class="corner bottom-right"></div>

    <!-- 播放器主体 -->
    <div class="player-card">
      <div v-if="!src" class="empty-state">
        <div class="grid-bg"></div> <!-- 科技感网格背景 -->
        <div class="content-box">
          <div class="icon-pulse">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"></rect>
              <line x1="7" y1="2" x2="7" y2="22"></line>
              <line x1="17" y1="2" x2="17" y2="22"></line>
              <line x1="2" y1="12" x2="22" y2="12"></line>
              <line x1="2" y1="7" x2="7" y2="7"></line>
              <line x1="2" y1="17" x2="7" y2="17"></line>
              <line x1="17" y1="17" x2="22" y2="17"></line>
              <line x1="17" y1="7" x2="22" y2="7"></line>
            </svg>
          </div>
          <div class="empty-title">WAITING FOR SIGNAL</div>
          <div class="empty-sub">点击右上角 “添加视频” 导入素材</div>
        </div>
      </div>

      <video
        v-else
        ref="video"
        class="video"
        :src="normalizedSrc"
        playsinline
        @timeupdate="emitTime"
        @loadedmetadata="emitDuration"
        @ended="$emit('ended')"
        @error="onError"
      ></video>
    </div>
  </div>
</template>

<script>
export default {
  name: 'VideoPlayer',
  props: {
    src: { type: String, default: '' },
    playbackRate: { type: Number, default: 1.0 }
  },
  computed: {
    normalizedSrc() {
      return this.src || ''
    }
  },
  watch: {
    playbackRate(val) {
      const v = this.$refs.video
      if (v) v.playbackRate = val
    }
  },
  methods: {
    onError() {
      const v = this.$refs.video
      console.error('VIDEO SRC:', this.normalizedSrc)
      console.error('VIDEO ERROR:', v && v.error)
      // 使用更优雅的通知方式代替 alert 会更好，暂时保持原逻辑
      alert('视频加载失败：通常是路径协议映射问题或文件不可访问。请看控制台输出。')
    },
    play() { return this.$refs.video?.play?.() },
    pause() { this.$refs.video?.pause?.() },
    stop() {
      const v = this.$refs.video
      if (!v) return
      v.pause()
      v.currentTime = 0
    },
    seek(t) {
      const v = this.$refs.video
      if (!v) return
      v.currentTime = Math.max(0, Math.min(v.duration || 0, t))
    },
    setVolume(vol) {
      const v = this.$refs.video
      if (!v) return
      v.volume = Math.max(0, Math.min(1, vol))
    },
    setMuted(m) {
      const v = this.$refs.video
      if (!v) return
      v.muted = !!m
    },
    setRate(r) {
      const v = this.$refs.video
      if (!v) return
      v.playbackRate = r
    },
    emitTime() {
      const v = this.$refs.video
      if (!v) return
      this.$emit('time', v.currentTime || 0)
    },
    emitDuration() {
      const v = this.$refs.video
      if (!v) return
      this.$emit('duration', v.duration || 0)
      v.playbackRate = this.playbackRate
    },
    async captureFrame() {
      const v = this.$refs.video
      if (!v) return null
      const canvas = document.createElement('canvas')
      canvas.width = v.videoWidth || 1280
      canvas.height = v.videoHeight || 720
      const ctx = canvas.getContext('2d')
      if (!ctx) return null
      ctx.drawImage(v, 0, 0, canvas.width, canvas.height)
      return canvas.toDataURL('image/png')
    }
  }
}
</script>

<style scoped>
/* 外部包装器：负责定位装饰元素 */
.player-wrapper {
  position: relative;
  width: 100%;
  height: 100%; /* 撑满父容器 */
  min-height: 480px;
  padding: 4px; /* 给边角装饰留一点空隙 */
}

/* 装饰性边角 (Cyberpunk Corners) */
.corner {
  position: absolute;
  width: 20px;
  height: 20px;
  border-color: rgba(0, 198, 251, 0.5); /* 使用强调色 */
  border-style: solid;
  pointer-events: none;
  transition: all 0.3s ease;
  z-index: 10;
}
.player-wrapper:hover .corner {
  width: 30px;
  height: 30px;
  border-color: #00c6fb;
  filter: drop-shadow(0 0 4px #00c6fb);
}

.top-left { top: 0; left: 0; border-width: 2px 0 0 2px; border-radius: 4px 0 0 0; }
.top-right { top: 0; right: 0; border-width: 2px 2px 0 0; border-radius: 0 4px 0 0; }
.bottom-left { bottom: 0; left: 0; border-width: 0 0 2px 2px; border-radius: 0 0 0 4px; }
.bottom-right { bottom: 0; right: 0; border-width: 0 2px 2px 0; border-radius: 0 0 4px 0; }

/* 播放器核心卡片 */
.player-card {
  width: 100%;
  height: 100%;
  background: #000;
  border-radius: 4px; /* 稍微硬朗一点的圆角 */
  overflow: hidden;
  position: relative;
  box-shadow: inset 0 0 20px rgba(0,0,0,0.8);
  border: 1px solid rgba(255, 255, 255, 0.05);
}

/* 视频元素 */
.video {
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: #000;
  display: block;
}

/* --- 空状态设计 --- */
.empty-state {
  height: 100%;
  width: 100%;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

/* 动态网格背景 */
.grid-bg {
  position: absolute;
  inset: 0;
  background-image: 
    linear-gradient(rgba(255, 255, 255, 0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
  background-size: 40px 40px;
  mask-image: radial-gradient(circle at center, black 40%, transparent 100%);
  -webkit-mask-image: radial-gradient(circle at center, black 40%, transparent 100%);
  z-index: 1;
}

.content-box {
  position: relative;
  z-index: 2;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
}

/* 图标呼吸动效 */
.icon-pulse {
  width: 80px;
  height: 80px;
  color: rgba(255,255,255,0.1);
  animation: breathe 3s infinite ease-in-out;
}
.icon-pulse svg {
  width: 100%;
  height: 100%;
  filter: drop-shadow(0 0 10px rgba(0, 198, 251, 0.2));
}

.empty-title {
  font-family: 'Courier New', monospace; /* 机械感字体 */
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 4px;
  color: rgba(255, 255, 255, 0.9);
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.2);
}

.empty-sub {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.4);
  background: rgba(255, 255, 255, 0.05);
  padding: 6px 12px;
  border-radius: 100px;
  border: 1px solid rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(4px);
}

@keyframes breathe {
  0%, 100% { 
    opacity: 0.8; 
    transform: scale(1); 
    color: rgba(255,255,255,0.1);
  }
  50% { 
    opacity: 1; 
    transform: scale(1.05); 
    color: rgba(0, 198, 251, 0.3); /* 呼吸时变蓝 */
  }
}
</style>