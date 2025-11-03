<template>
  <div class="home">
    <!-- header 原本留空，右上角浮动组件 -->
    <div class="user-top-right">
      <template v-if="userToken">
        <UserCenter />
      </template>
      <template v-else>
        <div class="links">
        <a  @click="goToLogin">登录</a> |
        <a  @click="goToRegister">注册</a>
      </div>
      </template>
    </div>

    <!-- header -->
    <header class="header">
      <h1>WordMate</h1>
      <p class="subtitle">每天积累一点，让英语更轻松。</p>
    </header>

    <!-- main -->
    <main class="main">
      <button class="btn primary" @click="goToLogin">开始背单词</button>
      <div v-if="!userToken" class="links">
        <a @click="goToLogin">登录</a> |
        <a @click="goToRegister">注册</a>
      </div>
    </main>

    <!-- footer -->
    <footer class="footer">
      <p>© 2025 WordMate. All rights reserved.</p>
    </footer>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
import { useUserStore } from "../store/user";
import UserCenter from "../components/UserCenter.vue";
import api from "../api.js";
import {storeToRefs} from "pinia";


const router = useRouter();
const userStore = useUserStore()
const { token: userToken } = storeToRefs(userStore)

const goToLogin = async () => {
  if(userToken.value) {
    const me = await api.get("/user/me", {
    });
    alert(me.data.id)
  }else {
    router.push("/login");
  }
}
const goToRegister = () => router.push("/register");
</script>

<style scoped>
.home {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  min-height: 100vh;
  text-align: center;
  background: #f9fafb;
  color: #333;
  font-family: "Segoe UI", sans-serif;
  position: relative; /* 为绝对定位的右上角组件提供基准 */
}

.header {
  margin-top: 80px;
}

h1 {
  font-size: 2.5rem;
  color: #1a73e8;
  margin-bottom: 10px;
}

.subtitle {
  font-size: 1.1rem;
  color: #555;
}

.main {
  margin-top: 50px;
}

.btn {
  padding: 12px 24px;
  border-radius: 8px;
  border: none;
  font-size: 1rem;
  cursor: pointer;
}

.btn.primary {
  background-color: #1a73e8;
  color: white;
  transition: background-color 0.2s;
}

.btn.primary:hover {
  background-color: #1669c1;
}

.links {
  margin-top: 20px;
  font-size: 0.9rem;
  color: #666;
}

.links a {
  cursor: pointer;
  color: #1a73e8;
  text-decoration: none;
}

.links a:hover {
  text-decoration: underline;
}

.footer {
  margin-bottom: 20px;
  font-size: 0.8rem;
  color: #999;
}

/* ===== 右上角用户组件 ===== */
.user-top-right {
  position: absolute;
  top: 20px;
  right: 30px;
}
</style>
