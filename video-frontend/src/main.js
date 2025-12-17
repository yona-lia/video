import { createApp } from 'vue'
import App from './App.vue'
import router from './router/index'

import './styles/theme.css'
import './styles/layout.css'

createApp(App).use(router).mount('#app')
