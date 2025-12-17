<template>
  <div class="card neon-card">
    <div class="card-header">
      <div class="header-left">
        <span class="icon-list"></span>
        <span class="title">PLAYLIST</span>
      </div>
      <div class="badge">{{ items.length }} CLIPS</div>
    </div>

    <div class="list-container" v-if="items.length > 0">
      <div
        v-for="(it, idx) in items"
        :key="it.id || idx"
        class="row"
        :class="{ active: idx === currentIndex }"
        @click="$emit('select', idx)"
      >
        <!-- 选中状态的发光指示条 -->
        <div class="indicator"></div>
        
        <div class="info">
          <div class="name" :title="it.name">{{ it.name }}</div>
          <div class="sub-info" v-if="idx === currentIndex">Now Playing</div>
        </div>

        <button class="btn-remove" @click.stop="$emit('remove', idx)">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>
    </div>

    <div v-else class="empty-state">
      <div class="empty-icon">📂</div>
      <div>列表为空</div>
    </div>

    <div class="card-footer">
      <button class="btn-clear" :disabled="items.length === 0" @click="$emit('clear')">
        <span>清空列表</span>
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PlayList',
  props: {
    items: { type: Array, default: () => [] },
    currentIndex: { type: Number, default: -1 }
  }
}
</script>

<style scoped>
/* 定义变量 */
.neon-card {
  --neon-purple: #bd34fe;
  --neon-blue: #00c6fb;
  --bg-dark: rgba(20, 20, 25, 0.6);
  --bg-active: linear-gradient(90deg, rgba(189, 52, 254, 0.15) 0%, rgba(0, 0, 0, 0) 100%);
  --border-color: rgba(255, 255, 255, 0.08);
  
  display: flex;
  flex-direction: column;
  height: 100%; /* 撑满父容器 */
  min-height: 360px;
  border-radius: 16px;
  background: var(--bg-dark);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border-color);
  overflow: hidden;
  position: relative;
  
  /* 呼吸光晕动画 */
  box-shadow: 0 0 15px rgba(0,0,0,0.5);
  animation: border-breathe 4s infinite ease-in-out;
}

/* 呼吸动画关键帧 */
@keyframes border-breathe {
  0%, 100% {
    box-shadow: 0 0 15px rgba(189, 52, 254, 0.1), inset 0 0 0 rgba(0,0,0,0);
    border-color: rgba(255, 255, 255, 0.08);
  }
  50% {
    box-shadow: 0 0 25px rgba(189, 52, 254, 0.3), inset 0 0 20px rgba(189, 52, 254, 0.05);
    border-color: rgba(189, 52, 254, 0.4);
  }
}

/* --- 顶部 Header --- */
.card-header {
  padding: 16px 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border-color);
  background: rgba(255,255,255,0.02);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.icon-list {
  width: 4px;
  height: 14px;
  background: linear-gradient(to bottom, var(--neon-blue), var(--neon-purple));
  border-radius: 2px;
  box-shadow: 0 0 8px var(--neon-purple);
}

.title {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 1px;
  color: #fff;
}

.badge {
  font-size: 10px;
  padding: 2px 8px;
  background: rgba(255,255,255,0.1);
  border-radius: 10px;
  color: rgba(255,255,255,0.6);
  font-weight: 600;
}

/* --- 列表区域 --- */
.list-container {
  flex: 1;
  overflow-y: auto;
  padding: 8px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

/* 自定义滚动条 */
.list-container::-webkit-scrollbar {
  width: 4px;
}
.list-container::-webkit-scrollbar-track {
  background: transparent;
}
.list-container::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}
.list-container::-webkit-scrollbar-thumb:hover {
  background: var(--neon-purple);
}

/* --- 列表单行 --- */
.row {
  position: relative;
  display: flex;
  align-items: center;
  padding: 10px 12px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
  border: 1px solid transparent;
  overflow: hidden;
}

/* Hover 效果 */
.row:hover {
  background: rgba(255, 255, 255, 0.03);
}

/* 选中项 (Active) 效果 */
.row.active {
  background: var(--bg-active);
  border: 1px solid rgba(189, 52, 254, 0.3);
}

.indicator {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: linear-gradient(to bottom, var(--neon-blue), var(--neon-purple));
  opacity: 0;
  transition: opacity 0.3s;
  box-shadow: 0 0 10px var(--neon-purple);
}

.row.active .indicator {
  opacity: 1;
}

.info {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
  padding-left: 6px;
}

.name {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.8);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: color 0.2s;
}

.row.active .name {
  color: #fff;
  font-weight: 600;
  text-shadow: 0 0 10px rgba(189, 52, 254, 0.6);
}

.sub-info {
  font-size: 10px;
  color: var(--neon-blue);
  opacity: 0.8;
}

/* 删除按钮 */
.btn-remove {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: none;
  background: transparent;
  color: rgba(255, 255, 255, 0.3);
  border-radius: 6px;
  cursor: pointer;
  opacity: 0; /* 默认隐藏 */
  transform: translateX(10px);
  transition: all 0.2s ease;
}

.btn-remove svg {
  width: 14px;
  height: 14px;
}

/* 鼠标悬停行时显示删除按钮 */
.row:hover .btn-remove {
  opacity: 1;
  transform: translateX(0);
}

.btn-remove:hover {
  background: rgba(255, 59, 48, 0.2);
  color: #ff3b30;
}

/* --- 空状态 --- */
.empty-state {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: rgba(255, 255, 255, 0.3);
  font-size: 13px;
}
.empty-icon {
  font-size: 24px;
  margin-bottom: 8px;
  opacity: 0.5;
  filter: grayscale(1);
}

/* --- 底部 Footer --- */
.card-footer {
  padding: 12px;
  border-top: 1px solid var(--border-color);
  background: rgba(0,0,0,0.2);
}

.btn-clear {
  width: 100%;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid var(--border-color);
  background: rgba(255, 255, 255, 0.03);
  color: rgba(255, 255, 255, 0.6);
  font-size: 12px;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-clear:hover:not(:disabled) {
  background: linear-gradient(90deg, rgba(189, 52, 254, 0.2), rgba(0, 198, 251, 0.2));
  color: #fff;
  border-color: rgba(189, 52, 254, 0.3);
  box-shadow: 0 0 12px rgba(189, 52, 254, 0.15);
}

.btn-clear:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}
</style>