import { createPinia } from 'pinia'
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'


const app = createApp(App)

app.config.devtools = true  // 开启 Vue Devtools

app.use(createPinia())
app.use(router)
app.mount('#app')
