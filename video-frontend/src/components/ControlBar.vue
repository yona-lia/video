<template>
  <div class="control-bar neon-panel">
    <!-- 装饰光效 -->
    <div class="glow-line"></div>

    <!-- 左侧：播放控制 -->
    <div class="group-left">
      <button 
        class="btn-icon play-btn" 
        :class="{ playing: isPlaying }"
        :disabled="!canPlay" 
        @click="$emit(isPlaying ? 'pause' : 'play')"
      >
        <svg v-if="isPlaying" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>
        <svg v-else viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>
      </button>

      <button class="btn-icon stop-btn" :disabled="!canPlay" @click="$emit('stop')">
        <svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="6" width="12" height="12"></rect></svg>
      </button>
      
      <div class="time-display mono">
        <span class="curr">{{ fmt(currentTime) }}</span>
        <span class="sep">/</span>
        <span class="total">{{ fmt(duration) }}</span>
      </div>
    </div>

    <!-- 中间：进度条 -->
    <div class="group-center">
      <div class="range-wrapper">
        <input
          class="cyber-range"
          type="range"
          min="0"
          :max="Math.max(duration, 0.0001)"
          step="0.05"
          :value="currentTime"
          :disabled="!canPlay"
          :style="progressStyle"
          @input="$emit('seek', Number($event.target.value))"
        />
        <!-- 进度条下方的装饰刻度 -->
        <div class="ticks">
          <span v-for="i in 10" :key="i"></span>
        </div>
      </div>
    </div>

    <!-- 右侧：倍速与音量 -->
    <div class="group-right">
      <div class="rate-wrapper">
        <div class="rate-label">SPEED</div>
        <select 
          class="cyber-select" 
          :value="playbackRate" 
          :disabled="!canPlay" 
          @change="$emit('rate', Number($event.target.value))"
        >
          <option :value="0.5">0.5x</option>
          <option :value="0.75">0.75x</option>
          <option :value="1">1.0x</option>
          <option :value="1.25">1.25x</option>
          <option :value="1.5">1.5x</option>
          <option :value="2">2.0x</option>
        </select>
        <div class="select-arrow">▼</div>
      </div>

      <div class="divider"></div>

      <VolumeControl
        :volume="volume"
        :muted="muted"
        :disabled="!canPlay"
        @volume="$emit('volume', $event)"
        @mute="$emit('mute', $event)"
      />
    </div>
  </div>
</template>

<script>
import VolumeControl from './VolumeControl.vue'
import { formatTime } from '@/utils/time'

export default {
  name: 'ControlBar',
  components: { VolumeControl },
  props: {
    canPlay: { type: Boolean, default: false },
    isPlaying: { type: Boolean, default: false },
    currentTime: { type: Number, default: 0 },
    duration: { type: Number, default: 0 },
    volume: { type: Number, default: 1 },
    muted: { type: Boolean, default: false },
    playbackRate: { type: Number, default: 1 }
  },
  computed: {
    // 动态计算进度条的背景填充比例
    progressStyle() {
      if (!this.duration) return { backgroundSize: '0% 100%' }
      const percent = (this.currentTime / this.duration) * 100
      return { backgroundSize: `${percent}% 100%` }
    }
  },
  methods: {
    fmt(t) {
      return formatTime(t)
    }
  }
}
</script>

<style scoped>
/* 定义局部变量 */
.neon-panel {
  --neon-blue: #00c6fb;
  --neon-purple: #bd34fe;
  --bg-dark: rgba(20, 22, 30, 0.8);
  --glass: rgba(255, 255, 255, 0.03);
  
  position: relative;
  border-radius: 16px;
  padding: 0 20px;
  height: 72px;
  background: var(--bg-dark);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.3);
  
  /* 呼吸光晕边框 */
  animation: panel-breathe 4s infinite ease-in-out;
}

@keyframes panel-breathe {
  0%, 100% { box-shadow: 0 0 15px rgba(0, 198, 251, 0.1); border-color: rgba(255,255,255,0.08); }
  50% { box-shadow: 0 0 25px rgba(189, 52, 254, 0.2); border-color: rgba(189, 52, 254, 0.3); }
}

/* 顶部装饰线 */
.glow-line {
  position: absolute;
  top: 0; left: 20px; right: 20px;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--neon-blue), transparent);
  opacity: 0.5;
}

/* --- 左侧控制区 --- */
.group-left { display: flex; align-items: center; gap: 12px; }

.btn-icon {
  width: 40px; 
  height: 40px;
  border-radius: 10px;
  border: none;
  background: var(--glass);
  color: #fff;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  position: relative;
  overflow: hidden;
}

.btn-icon svg { width: 18px; height: 18px; }

/* 播放按钮特殊样式 */
.play-btn {
  background: linear-gradient(135deg, rgba(0, 198, 251, 0.2), rgba(0, 91, 234, 0.2));
  border: 1px solid rgba(0, 198, 251, 0.3);
}
.play-btn:hover:not(:disabled) {
  background: var(--neon-blue);
  box-shadow: 0 0 15px var(--neon-blue);
  color: #000;
  transform: scale(1.05);
}
.play-btn.playing {
  background: linear-gradient(135deg, rgba(189, 52, 254, 0.2), rgba(120, 52, 254, 0.2));
  border-color: var(--neon-purple);
}
.play-btn.playing:hover:not(:disabled) {
  background: var(--neon-purple);
  box-shadow: 0 0 15px var(--neon-purple);
}

.stop-btn:hover:not(:disabled) {
  background: rgba(255, 59, 48, 0.2);
  color: #ff3b30;
}

.btn-icon:disabled { opacity: 0.3; cursor: not-allowed; filter: grayscale(1); }

.time-display {
  margin-left: 8px;
  font-size: 13px;
  color: var(--neon-blue);
  text-shadow: 0 0 5px rgba(0, 198, 251, 0.4);
  letter-spacing: 0.5px;
}
.time-display .sep { margin: 0 4px; color: rgba(255,255,255,0.3); }
.time-display .total { color: rgba(255,255,255,0.5); text-shadow: none; }

/* --- 中间进度条 --- */
.group-center { flex: 1; display: flex; flex-direction: column; justify-content: center; }

.range-wrapper { position: relative; width: 100%; height: 20px; display: flex; align-items: center; }

.cyber-range {
  -webkit-appearance: none;
  appearance: none; 
  width: 100%;
  height: 4px;
  border-radius: 2px;
  background-color: rgba(255, 255, 255, 0.1);
  background-image: linear-gradient(90deg, var(--neon-purple), var(--neon-blue));
  background-repeat: no-repeat;
  /* background-size 由 JS 动态控制 */
  outline: none;
  cursor: pointer;
  z-index: 2;
  transition: height 0.2s;
}

.cyber-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 0 10px #fff, 0 0 20px var(--neon-blue);
  cursor: grab;
  transition: transform 0.1s;
}
.cyber-range:hover::-webkit-slider-thumb { transform: scale(1.3); }
.cyber-range:active::-webkit-slider-thumb { cursor: grabbing; transform: scale(1.1); background: var(--neon-blue); }

/* 底部刻度装饰 */
.ticks {
  position: absolute;
  bottom: 0px;
  left: 0; right: 0;
  display: flex;
  justify-content: space-between;
  padding: 0 2px;
  pointer-events: none;
  opacity: 0.3;
}
.ticks span {
  width: 1px;
  height: 3px;
  background: var(--neon-blue);
}

/* --- 右侧设置区 --- */
.group-right { display: flex; align-items: center; gap: 16px; }

.divider { width: 1px; height: 24px; background: rgba(255,255,255,0.1); }

.rate-wrapper {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.rate-label {
  font-size: 8px;
  color: rgba(255,255,255,0.4);
  letter-spacing: 1px;
  position: absolute;
  top: -8px;
  left: 2px;
}

.cyber-select {
  appearance: none;
  background: transparent;
  border: none;
  color: #fff;
  font-family: 'Consolas', monospace;
  font-size: 13px;
  font-weight: 700;
  width: 60px;
  padding: 4px 0;
  cursor: pointer;
  z-index: 2;
  position: relative;
}
.cyber-select:focus { outline: none; color: var(--neon-blue); }
.cyber-select:disabled { color: rgba(255,255,255,0.2); cursor: not-allowed; }
.cyber-select option { background: #1a1a1a; color: #fff; }

.select-arrow {
  position: absolute;
  right: 0;
  top: 6px;
  font-size: 8px;
  color: var(--neon-blue);
  pointer-events: none;
}

.mono { font-family: 'JetBrains Mono', 'Consolas', monospace; }
</style>