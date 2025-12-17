import { reactive } from 'vue'

function baseName(p) {
  if (!p) return ''
  const s = p.replace(/\\/g, '/')
  return s.substring(s.lastIndexOf('/') + 1)
}

const state = reactive({
  items: [],
  currentIndex: -1
})

export default {
  state,

  add(paths) {
    const list = (paths || []).map((p) => ({
      id: `${Date.now()}-${Math.random().toString(16).slice(2)}`,
      path: p,
      name: baseName(p)
    }))
    state.items.push(...list)
    if (state.currentIndex === -1 && state.items.length > 0) state.currentIndex = 0
  },

  select(index) {
    if (index < 0 || index >= state.items.length) return
    state.currentIndex = index
  },

  remove(index) {
    if (index < 0 || index >= state.items.length) return
    state.items.splice(index, 1)
    if (state.items.length === 0) {
      state.currentIndex = -1
      return
    }
    if (state.currentIndex >= state.items.length) state.currentIndex = state.items.length - 1
  },

  clear() {
    state.items.splice(0, state.items.length)
    state.currentIndex = -1
  }
}
