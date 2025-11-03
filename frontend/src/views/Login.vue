<template>
  <div class="login">
    <h2>用户登录</h2>

    <input
      type="text"
      placeholder="用户名"
      v-model="username"
    />
    <input
      type="password"
      placeholder="密码"
      v-model="password"
    />
    <p v-if="message" :class="{ success: success, error: !success }">
      {{ message }}
    </p>
    <button @click="handleLogin">登录</button>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api"; // axios 配置文件
import { useUserStore } from "../store/user";

const router = useRouter();
const user = useUserStore();

const message = ref("");
const username = ref("");
const password = ref("");

// 登录函数
const handleLogin = async () => {
  if (!username.value || !password.value) {
    alert("用户名和密码不能为空！");
    return;
  }

  try {
    // 调用后端登录接口
    const res = await api.post("/user/login", {
      username: username.value,
      password: password.value,
    });
    console.log(res)


    if (res.data.code === 0) {
      // 登录成功，保存状态
      const token = res.data.data.access_token; // 假设后端返回 token
      user.login(username.value, token);
      alert("登录成功！");
      router.push("/"); // 跳转首页
    } else {
      message.value=res.data.msg;
    }
  } catch (err) {
    console.error(err);
    alert("登录接口请求失败");
    message.value=res.data.msg;
  }
};
</script>

<style scoped>
.login {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 100px;
}
input {
  margin: 8px 0;
  padding: 8px;
  width: 200px;
}
button {
  margin-top: 12px;
  padding: 10px 20px;
  background-color: #1a73e8;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.2s;
}
button:hover {
  background-color: #1669c1;
}
</style>
