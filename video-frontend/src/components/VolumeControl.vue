<template>
  <div class="vol-control" :class="{ disabled }">
    <!-- 静音按钮：使用 SVG 替代 Emoji -->
    <button 
      class="btn-icon" 
      :class="{ active: muted || volume === 0 }"
      :disabled="disabled" 
      @click="$emit('mute', !muted)"
    >
      <svg v-if="muted || volume === 0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M11 5L6 9H2v6h4l5 4V5z"></path>
        <line x1="23" y1="9" x2="17" y2="15"></line>
        <line x1="17" y1="9" x2="23" y2="15"></line>
      </svg>
      <svg v-else-if="volume < 0.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
        <path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path>
      </svg>
      <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
        <path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path>
      </svg>
    </button>

    <!-- 音量滑块：增加进度条填充效果 -->
    <div class="slider-wrapper">
      <input
        class="slider"
        type="range"
        min="0"
        max="1"
        step="0.01"
        :disabled="disabled"
        :value="muted ? 0 : volume"
        :style="sliderStyle"
        @input="$emit('volume', Number($event.target.value))"
      />
    </div>
  </div>
</template>

<script>
export default {
  name: 'VolumeControl',
  props: {
    volume: { type: Number, default: 1 },
    muted: { type: Boolean, default: false },
    disabled: { type: Boolean, default: false }
  },
  computed: {
    // 动态计算滑块背景，实现左侧高亮，右侧暗淡的效果
    sliderStyle() {
      const val = this.muted ? 0 : this.volume
      const percentage = val * 100
      return {
        backgroundSize: `${percentage}% 100%`
      }
    }
  }
}
</script>

<style scoped>
/* 复用之前定义的主题变量，如果没有定义则使用 fallback */
.vol-control {
  --primary: #00c6fb;
  --primary-glow: rgba(0, 198, 251, 0.6);
  --track-bg: rgba(255, 255, 255, 0.1);
  --thumb-size: 12px;
  --height: 36px;
  
  display: flex;
  align-items: center;
  gap: 12px;
  height: var(--height);
  padding: 0 4px;
  opacity: 1;
  transition: opacity 0.3s;
}

.vol-control.disabled {
  opacity: 0.5;
  pointer-events: none;
}

/* --- 按钮样式 --- */
.btn-icon {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: none;
  background: transparent;
  color: #fff;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  position: relative;
  overflow: hidden;
}

.btn-icon:hover {
  background: rgba(255, 255, 255, 0.1);
  color: var(--primary);
  text-shadow: 0 0 8px var(--primary-glow);
}

.btn-icon svg {
  width: 20px;
  height: 20px;
  filter: drop-shadow(0 0 2px rgba(0,0,0,0.5));
}

.btn-icon.active {
  color: #ff4757; /* 静音时显示红色 */
}

/* --- 滑块容器 --- */
.slider-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  width: 100px; /* 控制滑块总宽度 */
  height: 100%;
}

/* --- Input Range 核心美化 --- */
.slider {
  -webkit-appearance: none; /* 清除默认样式 */
  appearance: none;  
  width: 100%;
  height: 4px;
  border-radius: 4px;
  cursor: pointer;
  outline: none;
  
  /* 轨道背景逻辑：使用线性渐变 + background-size 模拟进度条 */
  background-image: linear-gradient(90deg, var(--primary), var(--primary));
  background-size: 100% 100%; /* 这里会被 JS 动态覆盖 */
  background-repeat: no-repeat;
  background-color: var(--track-bg); /* 未填充部分的颜色 */
  
  transition: height 0.2s;
}

/* 滑块轨道 hover 变粗，增加可操作感 */
.slider-wrapper:hover .slider {
  height: 6px;
}

/* --- 滑块圆点 (Thumb) - Webkit (Chrome/Electron) --- */
.slider::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: var(--thumb-size);
  height: var(--thumb-size);
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 0 10px var(--primary-glow);
  cursor: grab;
  transition: transform 0.1s, box-shadow 0.2s;
  margin-top: 0; /* Align perfectly */
}

.slider:hover::-webkit-slider-thumb {
  transform: scale(1.2);
  box-shadow: 0 0 15px var(--primary-glow), 0 0 5px #fff;
}

.slider:active::-webkit-slider-thumb {
  transform: scale(0.95);
  cursor: grabbing;
}

/* --- Firefox 兼容 (可选) --- */
.slider::-moz-range-thumb {
  width: var(--thumb-size);
  height: var(--thumb-size);
  border: none;
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 0 10px var(--primary-glow);
  cursor: grab;
}
</style>