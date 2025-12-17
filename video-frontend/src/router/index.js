import { createRouter, createWebHashHistory } from 'vue-router'
import PlayerView from '@/views/PlayerView.vue'

const routes = [
  { path: '/', name: 'Player', component: PlayerView }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

export default router
