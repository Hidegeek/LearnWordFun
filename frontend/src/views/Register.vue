<template>
  <div class="register">
    <h2>注册新用户</h2>

    <form @submit.prevent="handleSubmit">
      <input
        v-model="username"
        type="text"
        placeholder="用户名"
        required
      />
      <input
        v-model="password"
        type="password"
        placeholder="密码"
        required
      />
      <button type="submit" :disabled="loading">
        {{ loading ? "提交中..." : "注册" }}
      </button>
    </form>

    <p v-if="message" :class="{ success: success, error: !success }">
      {{ message }}
    </p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import api from "../api";
import router from "../router/index.js";

const username = ref("");
const password = ref("");
const message = ref("");
const success = ref(false);
const loading = ref(false);

const handleSubmit = async () => {
  if (!username.value || !password.value) {
    message.value = "请输入用户名和密码";
    success.value = false;
    return;
  }

  loading.value = true;
  message.value = "";

  try {
    const res = await api.post("/user/register", {
      username: username.value,
      password: password.value,
    });

    if (res.code === 0) {
      message.value = "注册成功！请登录";
      success.value = true;
      alert("注册成功请登录")
      router.push("/login")
      username.value = "";
      password.value = "";
    } else {
      message.value = res.msg || "注册失败，请重试";
      success.value = false;
    }
  } catch (error) {
    message.value = "请求失败，请检查网络或服务器。";
    success.value = false;
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.register {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 100px;
  font-family: "Segoe UI", sans-serif;
}
form {
  display: flex;
  flex-direction: column;
  width: 240px;
}
input {
  margin: 8px 0;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
}
button {
  padding: 10px;
  margin-top: 10px;
  background-color: #34a853;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
}
button:disabled {
  background-color: #9ccc9c;
}
.success {
  color: #34a853;
  margin-top: 15px;
}
.error {
  color: #e74c3c;
  margin-top: 15px;
}
</style>
