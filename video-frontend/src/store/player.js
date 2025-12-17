import { reactive } from 'vue'

const state = reactive({
  isPlaying: false,
  currentTime: 0,
  duration: 0,
  volume: 1,
  muted: false,
  playbackRate: 1
})

export default {
  state,
  setPlaying(v) { state.isPlaying = !!v },
  setCurrentTime(t) { state.currentTime = Number(t) || 0 },
  setDuration(d) { state.duration = Number(d) || 0 },
  setVolume(v) { state.volume = Math.max(0, Math.min(1, Number(v))) },
  setMuted(m) { state.muted = !!m },
  setRate(r) { state.playbackRate = Number(r) || 1 }
}
