import axios from "axios";
import {useUserStore} from "./store/user.js";

// 设置后端接口基础地址
const api = axios.create({
  baseURL: "http://127.0.0.1:8000", // FastAPI 服务地址
  timeout: 5000,
});

// 在请求发送前拦截，自动加 token
api.interceptors.request.use((config) => {
    const userStore = useUserStore();
    if (userStore.token) {
        config.headers.Authorization = `Bearer ${userStore.token}`;
    }
    return config;
}, (error) => Promise.reject(error));

// 统一错误处理（可选）
api.interceptors.response.use(
    (response) => response,
    (error) => {
        console.error("API 请求错误：", error.response?.data || error.message);
        return Promise.reject(error);
    }
);

export default api;
