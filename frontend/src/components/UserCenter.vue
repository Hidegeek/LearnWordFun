<template>
  <div class="p-6 bg-white rounded-2xl shadow-md w-[320px] text-center">
    <h2 class="text-xl font-bold mb-4">👋 欢迎回来，{{ user.username }}</h2>
    <p class="text-gray-600 mb-4">今日学习进度：{{ progress }} / 20 单词</p>
    <button
      @click="handleLogout"
      class="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-xl transition"
    >
      退出登录
    </button>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useUserStore } from "../store/user";

const user = useUserStore();
const progress = ref(8); // 这里先写死，后续可接后端数据

const handleLogout = () => {
  user.logout();
  alert("已退出登录");
  window.location.reload();
};
</script>
