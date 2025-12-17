<template>
  <div class="page cyberpunk-theme">
    <!-- 动态背景层 -->
    <div class="cyber-grid"></div>
    <div class="scan-line"></div>
    <div class="vignette"></div>

    <header class="topbar">
      <div class="brand">
        <div class="brand-icon">
          <div class="icon-inner"></div>
        </div>
        <div class="brand-info">
          <div class="title">NEON_EDITOR <span class="version">v3.0</span></div>
          <div class="status">SYSTEM ONLINE</div>
        </div>
      </div>

      <div class="topbar-actions">
        <!-- 唯一的添加按钮，设计成核心启动键 -->
        <button class="btn-cyber" @click="onAddVideos">
          <span class="btn-content">
            <span class="icon-plus">+</span> 添加视频
          </span>
          <div class="glitch-effect"></div>
        </button>
      </div>
    </header>

    <main class="content">
      <section class="left-panel">
        <div class="player-wrapper">
          <div class="deco-corner tl"></div>
          <div class="deco-corner tr"></div>
          <div class="deco-corner bl"></div>
          <div class="deco-corner br"></div>
          
          <div class="player-container">
            <VideoPlayer
              ref="playerRef"
              :src="currentSrc"
              :playbackRate="player.playbackRate"
              @time="onTime"
              @duration="onDuration"
              @ended="onEnded"
            />
          </div>
        </div>

        <div class="control-container">
          <ControlBar
            :isPlaying="player.isPlaying"
            :currentTime="player.currentTime"
            :duration="player.duration"
            :volume="player.volume"
            :muted="player.muted"
            :playbackRate="player.playbackRate"
            :canPlay="!!currentSrc"
            @play="onPlay"
            @pause="onPause"
            @stop="onStop"
            @seek="onSeek"
            @volume="onVolume"
            @mute="onMute"
            @rate="onRate"
          />
        </div>
      </section>

      <aside class="right-panel">
        <!-- 播放列表：占据剩余空间，内部滚动 -->
        <div class="panel-wrapper playlist-section">
          <div class="panel-header">
            <span class="deco-dot"></span> PLAYLIST_QUEUE
          </div>
          <div class="panel-body scroll-area">
            <PlayList
              :items="playlist.items"
              :currentIndex="playlist.currentIndex"
              @select="onSelect"
              @remove="onRemove"
              @clear="onClear"
            />
          </div>
        </div>

        <!-- 工具箱：固定高度，不被压缩 -->
        <div class="panel-wrapper tools-section">
          <div class="panel-header">
            <span class="deco-dot warning"></span> QUICK_ACTIONS
          </div>
          <div class="panel-body">
            <ToolPanel
              :disabled="!currentPath"
              @convert="openTask('convert')"
              @extract="openTask('extract')"
              @screenshot="openTask('screenshot')"
              @watermark="openTask('watermark')"
            />
          </div>
        </div>
      </aside>
    </main>

    <TaskDialog
      v-if="taskDialog.open"
      :mode="taskDialog.mode"
      :input="currentPath"
      @close="taskDialog.open = false"
      @done="onTaskDone"
    />
  </div>
</template>

<script>
// 逻辑部分保持完全一致，不作修改
import VideoPlayer from '@/components/VideoPlayer.vue'
import ControlBar from '@/components/ControlBar.vue'
import PlayList from '@/components/PlayList.vue'
import ToolPanel from '@/components/ToolPanel.vue'
import TaskDialog from '@/components/TaskDialog.vue'

import playerStore from '@/store/player'
import playlistStore from '@/store/playlist'

export default {
  name: 'PlayerView',
  components: { VideoPlayer, ControlBar, PlayList, ToolPanel, TaskDialog },
  data() {
    return {
      player: playerStore.state,
      playlist: playlistStore.state,
      taskDialog: {
        open: false,
        mode: 'convert'
      }
    }
  },
  computed: {
    currentSrc() {
      const idx = this.playlist.currentIndex
      if (idx < 0 || idx >= this.playlist.items.length) return ''
      const p = this.playlist.items[idx].path
      return window.electronAPI?.toLocalVideoURL?.(p) || ''
    },
    currentPath() {
      const idx = this.playlist.currentIndex
      if (idx < 0 || idx >= this.playlist.items.length) return ''
      return this.playlist.items[idx].path || ''
    }
  },
  methods: {
    async onAddVideos() {
      const paths = await window.electronAPI?.openVideos?.()
      if (!paths || paths.length === 0) return
      playlistStore.add(paths)
      if (this.playlist.currentIndex === -1 && this.playlist.items.length > 0) {
        playlistStore.select(0)
      }
    },
    onSelect(index) {
      playlistStore.select(index)
      this.onStop()
      this.$nextTick(() => this.onPlay())
    },
    onRemove(index) { playlistStore.remove(index) },
    onClear() { this.onStop(); playlistStore.clear() },
    onTime(t) { playerStore.setCurrentTime(t) },
    onDuration(d) { playerStore.setDuration(d) },
    onEnded() {
      if (this.playlist.currentIndex + 1 < this.playlist.items.length) {
        this.onSelect(this.playlist.currentIndex + 1)
      } else {
        playerStore.setPlaying(false)
      }
    },
    onPlay() {
      if (!this.currentSrc) return
      this.$refs.playerRef?.play?.()
      playerStore.setPlaying(true)
    },
    onPause() {
      this.$refs.playerRef?.pause?.()
      playerStore.setPlaying(false)
    },
    onStop() {
      this.$refs.playerRef?.stop?.()
      playerStore.setPlaying(false)
      playerStore.setCurrentTime(0)
    },
    onSeek(t) {
      this.$refs.playerRef?.seek?.(t)
      playerStore.setCurrentTime(t)
    },
    onVolume(v) {
      this.$refs.playerRef?.setVolume?.(v)
      playerStore.setVolume(v)
      if (v > 0 && this.player.muted) playerStore.setMuted(false)
    },
    onMute(m) {
      this.$refs.playerRef?.setMuted?.(m)
      playerStore.setMuted(m)
    },
    onRate(r) {
      this.$refs.playerRef?.setRate?.(r)
      playerStore.setRate(r)
    },
    openTask(mode) {
      this.taskDialog.mode = mode
      this.taskDialog.open = true
    },
    onTaskDone(payload) {
      this.taskDialog.open = false
      if (payload?.outputPath) {
        window.electronAPI?.showItemInFolder?.(payload.outputPath)
      }
    }
  }
}
</script>

<style scoped>
/* ================= 赛博朋克主题变量 ================= */
:root {
  --neon-bg: #050510;
  --neon-panel: rgba(13, 15, 25, 0.7);
  --neon-purple: #bd34fe;
  --neon-blue: #00f0ff;
  --neon-border: rgba(0, 240, 255, 0.2);
  --glass-bg: rgba(255, 255, 255, 0.03);
  --text-main: #e0faff;
  
  --font-mono: 'JetBrains Mono', 'Consolas', monospace;
}

/* ================= 全局布局与背景 ================= */
.page {
  height: 100vh;
  width: 100%;
  display: flex;
  flex-direction: column;
  background-color: var(--neon-bg);
  color: var(--text-main);
  font-family: var(--font-mono); /* 使用等宽字体增加科技感 */
  overflow: hidden;
  position: relative;
  user-select: none;
}

/* 赛博网格背景 */
.cyber-grid {
  position: absolute;
  inset: 0;
  background-image: 
    linear-gradient(rgba(189, 52, 254, 0.1) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0, 240, 255, 0.1) 1px, transparent 1px);
  background-size: 50px 50px;
  perspective: 1000px;
  transform: scale(1.2);
  z-index: 0;
  opacity: 0.3;
}

/* 扫描线动画 */
.scan-line {
  position: absolute;
  top: 0; left: 0; right: 0; height: 2px;
  background: rgba(0, 240, 255, 0.3);
  box-shadow: 0 0 10px var(--neon-blue);
  animation: scan 6s linear infinite;
  z-index: 0;
  opacity: 0.5;
}

@keyframes scan {
  0% { top: -10%; opacity: 0; }
  10% { opacity: 0.5; }
  90% { opacity: 0.5; }
  100% { top: 110%; opacity: 0; }
}

/* 暗角效果 */
.vignette {
  position: absolute;
  inset: 0;
  background: radial-gradient(circle, transparent 40%, #000 100%);
  pointer-events: none;
  z-index: 1;
}

/* ================= 顶部 HUD 导航栏 ================= */
.topbar {
  height: 54px; /* 变窄 */
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  background: rgba(5, 5, 16, 0.85);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--neon-border);
  box-shadow: 0 2px 20px rgba(189, 52, 254, 0.15);
  z-index: 10;
  position: relative;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand-icon {
  width: 32px; height: 32px;
  background: linear-gradient(135deg, var(--neon-blue), var(--neon-purple));
  clip-path: polygon(20% 0%, 100% 0, 100% 80%, 80% 100%, 0 100%, 0% 20%);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 15px var(--neon-purple);
}

.icon-inner {
  width: 14px; height: 14px;
  background: #000;
  clip-path: polygon(20% 0%, 100% 0, 100% 80%, 80% 100%, 0 100%, 0% 20%);
}

.brand-info { display: flex; flex-direction: column; line-height: 1; }
.title { font-weight: 800; font-size: 16px; letter-spacing: 1px; color: #fff; text-shadow: 0 0 10px rgba(0,240,255,0.5); }
.version { font-size: 10px; color: var(--neon-purple); margin-left: 4px; }
.status { font-size: 10px; color: var(--neon-blue); opacity: 0.7; margin-top: 4px; letter-spacing: 2px; }

/* 酷炫添加按钮 */
.btn-cyber {
  position: relative;
  border: none;
  background: transparent;
  padding: 0;
  cursor: pointer;
}

.btn-content {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(1, 238, 255, 0.863);
  border: 1px solid var(--neon-blue);
  color: var(--neon-blue);
  padding: 6px 16px;
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 13px;
  letter-spacing: 1px;
  clip-path: polygon(10px 0, 100% 0, 100% calc(100% - 10px), calc(100% - 10px) 100%, 0 100%, 0 10px);
  transition: all 0.3s;
}

.icon-plus { font-size: 16px; font-weight: bold; }

.btn-cyber:hover .btn-content {
  background: var(--neon-blue);
  color: #9b11e5;
  box-shadow: 0 0 20px var(--neon-blue);
  text-shadow: none;
}

.btn-cyber:active .btn-content { transform: scale(0.98); }

/* ================= 主内容区域 ================= */
.content {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 320px; /* 右侧宽度固定 */
  gap: 16px;
  padding: 16px;
  overflow: hidden; /* 防止页面级滚动 */
  z-index: 2;
}

/* 左侧区域 */
.left-panel {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-width: 0;
  height: 100%;
}

.player-wrapper {
  flex: 1;
  position: relative;
  min-height: 0;
}

/* 装饰性边角 (HUD Corners) */
.deco-corner {
  position: absolute;
  width: 20px; height: 20px;
  border: 2px solid var(--neon-blue);
  z-index: 5;
  pointer-events: none;
  box-shadow: 0 0 10px var(--neon-blue);
}
.tl { top: -2px; left: -2px; border-right: none; border-bottom: none; }
.tr { top: -2px; right: -2px; border-left: none; border-bottom: none; }
.bl { bottom: -2px; left: -2px; border-right: none; border-top: none; }
.br { bottom: -2px; right: -2px; border-left: none; border-top: none; }

.player-container {
  width: 100%; height: 100%;
  background: #000;
  border: 1px solid rgba(0, 240, 255, 0.1);
}

.control-container {
  height: 72px;
  flex-shrink: 0; /* 防止被压缩 */
}

/* ================= 右侧面板 (核心布局修复) ================= */
.right-panel {
  display: flex;
  flex-direction: column;
  gap: 16px;
  height: 100%; /* 占满父容器高度 */
  overflow: hidden; /* 内部滚动，不溢出 */
}

/* 通用面板容器 */
.panel-wrapper {
  background: var(--neon-panel);
  border: 1px solid rgba(189, 52, 254, 0.2);
  backdrop-filter: blur(10px);
  display: flex;
  flex-direction: column;
  overflow: hidden; /* 关键 */
}

.panel-header {
  height: 36px;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 0 12px;
  background: rgba(189, 52, 254, 0.1);
  border-bottom: 1px solid rgba(189, 52, 254, 0.2);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1px;
  color: var(--neon-purple);
}

.deco-dot {
  width: 6px; height: 6px;
  background: var(--neon-blue);
  box-shadow: 0 0 8px var(--neon-blue);
  border-radius: 50%;
}
.deco-dot.warning { background: #ffbd2e; box-shadow: 0 0 8px #ffbd2e; }

/* 播放列表区域：自适应高度 */
.playlist-section {
  flex: 1; /* 占据剩余所有空间 */
  min-height: 0; /* 允许压缩，触发滚动 */
}

.scroll-area {
  flex: 1;
  overflow-y: auto; /* 仅此处滚动 */
  height: 100%;
}

/* 工具箱区域：固定高度 */
.tools-section {
  flex-shrink: 0; /* 禁止被压缩 */
  height: auto; /* 由内容撑开 */
  max-height: 50%; /* 防止太大 */
}

.panel-body {
  padding: 0;
}

/* 滚动条美化 */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(0, 240, 255, 0.2); border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: var(--neon-blue); }
</style>