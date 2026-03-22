<template>
  <div class="login-container">
    <!-- 左侧品牌展示区 -->
    <div class="brand-section" :class="{ 'expanded': !showForm }">
      <div class="brand-content">
        <!-- 浮动装饰元素 -->
        <div class="floating-elements">
          <div class="emoji-float emoji-1">😊</div>
          <div class="emoji-float emoji-2">😐</div>
          <div class="emoji-float emoji-3">😢</div>
          <div class="bubble-float bubble-1"></div>
          <div class="bubble-float bubble-2"></div>
          <div class="bubble-float bubble-3"></div>
        </div>

        <!-- 主视觉内容 -->
        <div class="brand-visual">
          <div class="logo-circle">
            <svg class="logo-icon" width="80" height="80" viewBox="0 0 24 24" fill="none">
              <path
                d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"
                stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              <circle cx="9" cy="11" r="1" fill="currentColor" />
              <circle cx="15" cy="11" r="1" fill="currentColor" />
              <path d="M9 15c.5.7 1.3 1 2 1s1.5-.3 2-1" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </div>

          <h1 class="brand-title">智能数据分析系统</h1>
          <p class="brand-subtitle">Intelligent Data Analysis System</p>

          <!-- 数据可视化装饰 -->
          <div class="data-decoration">
            <div class="sentiment-bar positive"></div>
            <div class="sentiment-bar neutral"></div>
            <div class="sentiment-bar negative"></div>
          </div>

          <p class="brand-description">
            基于先进算法，提供专业的数据分析与可视化服务
          </p>

          <!-- 开始按钮 - 只在表单未显示时显示 -->
          <transition name="fade">
            <div v-if="!showForm" class="start-action">
              <button @click="showForm = true" class="start-btn">
                <span>开始使用</span>
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <line x1="5" y1="12" x2="19" y2="12" />
                  <polyline points="12 5 19 12 12 19" />
                </svg>
              </button>
              <p class="hint-text">点击进入登录</p>
            </div>
          </transition>
        </div>
      </div>
    </div>

    <!-- 右侧登录表单区 - 添加显示/隐藏动画 -->
    <transition name="slide-form">
      <div v-if="showForm" class="form-section">
        <div class="form-wrapper">
          <!-- 装饰性背景 -->
          <div class="form-bg-decorations">
            <div class="decoration-dot dot-1"></div>
            <div class="decoration-dot dot-2"></div>
            <div class="decoration-dot dot-3"></div>
            <div class="decoration-line line-1"></div>
            <div class="decoration-line line-2"></div>
          </div>

          <!-- Logo -->
          <div class="form-logo">
            <div class="logo-wrapper">
              <img src="@/assets/logo.svg" alt="logo" class="logo" />
              <div class="logo-glow"></div>
            </div>
          </div>

          <!-- 标签切换 -->
          <div class="tab-switch">
            <div class="tab-slider" :class="{ 'slide-right': !isLogin }"></div>
            <button :class="['tab-btn', { active: isLogin }]"
              @click="isLogin = true; errorMessage = ''; successMessage = ''">
              <span class="tab-icon">🔐</span>
              <span>登录</span>
            </button>
            <button :class="['tab-btn', { active: !isLogin }]"
              @click="isLogin = false; errorMessage = ''; successMessage = ''">
              <span class="tab-icon">✨</span>
              <span>注册</span>
            </button>
          </div>

          <!-- 登录/注册表单 -->
          <form @submit.prevent="isLogin ? handleLogin() : handleRegister()" class="login-form">
            <!-- 用户名 -->
            <div class="input-group">
              <div class="input-wrapper-enhanced">
                <div class="input-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
                    <circle cx="12" cy="7" r="4" />
                  </svg>
                </div>
                <input v-model="username" type="text" placeholder="请输入用户名" required class="form-input" />
                <div class="input-border-glow"></div>
              </div>
            </div>

            <!-- 邮箱（仅注册） -->
            <div class="input-group" v-if="!isLogin">
              <div class="input-wrapper-enhanced">
                <div class="input-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z" />
                    <polyline points="22,6 12,13 2,6" />
                  </svg>
                </div>
                <input v-model="email" type="email" placeholder="请输入邮箱" required class="form-input" />
                <div class="input-border-glow"></div>
              </div>
            </div>

            <!-- 手机号（仅注册） -->
            <div class="input-group" v-if="!isLogin">
              <div class="input-wrapper-enhanced">
                <div class="input-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <rect x="5" y="2" width="14" height="20" rx="2" ry="2" />
                    <line x1="12" y1="18" x2="12.01" y2="18" />
                  </svg>
                </div>
                <input v-model="phone" type="text" placeholder="请输入手机号" required class="form-input" />
                <div class="input-border-glow"></div>
              </div>
            </div>

            <!-- 密码 -->
            <div class="input-group">
              <div class="input-wrapper-enhanced">
                <div class="input-icon">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2" />
                    <path d="M7 11V7a5 5 0 0 1 10 0v4" />
                  </svg>
                </div>
                <input v-model="password" :type="showPassword ? 'text' : 'password'" placeholder="请输入密码" required
                  class="form-input" />
                <div class="input-action" @click="showPassword = !showPassword">
                  <svg v-if="!showPassword" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                    stroke-width="2">
                    <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z" />
                    <circle cx="12" cy="12" r="3" />
                  </svg>
                  <svg v-else width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                    stroke-width="2">
                    <path
                      d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24" />
                    <line x1="1" y1="1" x2="23" y2="23" />
                  </svg>
                </div>
                <div class="input-border-glow"></div>
              </div>
            </div>

            <!-- 角色选择（仅注册） -->
            <div class="role-selection" v-if="!isLogin">
              <div class="role-label">选择角色</div>
              <div class="role-buttons">
                <button type="button" v-for="role in roles" :key="role.role"
                  :class="['role-btn', { 'active': selectedRole === role.role }]" @click="selectedRole = role.role">
                  <span class="role-icon">{{ role.role === 'admin' ? '👑' : '👤' }}</span>
                  <span>{{ role.display_name }}</span>
                </button>
              </div>
            </div>

            <!-- 记住我 & 忘记密码（仅登录） -->
            <div class="form-options" v-if="isLogin">
              <label class="remember-checkbox">
                <input type="checkbox" v-model="rememberMe" />
                <span class="checkbox-custom"></span>
                <span class="checkbox-label">记住密码</span>
              </label>
              <a href="#" class="forgot-link">忘记密码？</a>
            </div>

            <!-- 错误/成功提示 -->
            <transition name="alert-fade">
              <div class="alert error" v-if="errorMessage">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10" />
                  <line x1="12" y1="8" x2="12" y2="12" />
                  <line x1="12" y1="16" x2="12.01" y2="16" />
                </svg>
                {{ errorMessage }}
              </div>
            </transition>

            <transition name="alert-fade">
              <div class="alert success" v-if="successMessage">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14" />
                  <polyline points="22 4 12 14.01 9 11.01" />
                </svg>
                {{ successMessage }}
              </div>
            </transition>

            <!-- 提交按钮 -->
            <button type="submit" class="submit-btn">
              {{ isLogin ? '登 录' : '注 册' }}
            </button>
          </form>

          <!-- 返回按钮 -->
          <button @click="showForm = false" class="back-to-home">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <line x1="19" y1="12" x2="5" y2="12" />
              <polyline points="12 19 5 12 12 5" />
            </svg>
            <span>返回</span>
          </button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useUserStore } from "@/stores/userStore";
import http from "@/utils/http";

const username = ref("");
const password = ref("");
const email = ref("");
const phone = ref("");
const rememberMe = ref(false);
const isLogin = ref(true);
const showPassword = ref(false);
const showForm = ref(false);
const errorMessage = ref("");
const successMessage = ref("");
const router = useRouter();
const userStore = useUserStore();

// 角色选择
const roles = [
  { role: 'admin', display_name: '管理员', allow: ['analysis', 'predict', 'pet', 'document_management', 'users', 'dataset', 'history', 'log'] },
  { role: 'user', display_name: '用户', allow: ['analysis', 'predict', 'pet', 'document_management', 'users', 'dataset', 'history'] }
];
const selectedRole = ref(roles[0].role); // 默认选择第一个角色

// 页面加载时检查本地存储
onMounted(() => {
  // 检查是否已登录
  const sessionId = localStorage.getItem("sessionId");
  if (sessionId) {
    router.push("/home");
    return;
  }
  const savedCredentials = localStorage.getItem("userCredentials");
  if (savedCredentials) {
    const credentials = JSON.parse(savedCredentials);
    username.value = credentials.username;
    password.value = credentials.password;
    rememberMe.value = true;
  }
});

// 处理注册
async function handleRegister() {
  errorMessage.value = "";
  successMessage.value = "";
  try {
    const response = await http.post('/api/users/users/', {
      username: username.value,
      email: email.value,
      password: password.value,
      phone: phone.value,
      role: selectedRole.value
    });
    const data = response.data;
    if (data.code === 200) {
      successMessage.value = data.message || "注册成功，请登录";
      // 3秒后切换到登录表单
      setTimeout(() => {
        isLogin.value = true;
        successMessage.value = "";
      }, 3000);
    } else {
      errorMessage.value = data.message || "注册失败";
    }
  } catch (error) {
    errorMessage.value = error.response?.data?.message || error.message || '注册过程中发生错误';
  }
}

// 处理登录
async function handleLogin() {
  console.log(username.value, password.value);
  errorMessage.value = "";
  successMessage.value = "";
  try {
    const response = await http.post('/api/users/users/login/', {
      username: username.value,
      password: password.value
    });
    const data = response.data;
    if (data.code === 200) {
      // 获取用户信息
      const userData = data.data;

      // 根据角色获取权限
      const roleConfig = roles.find(role => role.role === userData.role);
      const userPermissions = roleConfig ? roleConfig.allow : [];

      // 保存用户信息到localStorage
      localStorage.setItem("userId", userData.user_id);
      localStorage.setItem("username", userData.username);
      localStorage.setItem("userRole", userData.role);
      localStorage.setItem("userPermissions", JSON.stringify(userPermissions));

      // 生成一个会话标识，用于判断用户是否登录
      const sessionId = Date.now().toString();
      localStorage.setItem("sessionId", sessionId);

      // 保存用户信息到store
      userStore.setUsername(userData.username);
      userStore.setUserId(userData.user_id);
      userStore.setUserRole(userData.role);
      userStore.setUserPermissions(userPermissions);

      // 处理"记住我"逻辑
      if (rememberMe.value) {
        // 保存凭据到本地存储
        const credentials = {
          username: username.value,
          password: password.value
        };
        localStorage.setItem("userCredentials", JSON.stringify(credentials));
      } else {
        // 如果未选中"记住我"，清除本地存储
        localStorage.removeItem("userCredentials");
      }

      // 导航到首页
      router.push("/home");
    } else {
      errorMessage.value = data.message || "登录失败";
    }
  } catch (error) {
    errorMessage.value = error.response?.data?.message || error.message || '登录过程中发生错误';
  }
}
</script>
<style scoped>

/* ==================== 全局容器 ==================== */
.login-container {
  width: 100%;
  min-height: 100vh;
  display: flex;
  background: linear-gradient(135deg, #4A90E2 0%, #357ABD 50%, #2C5AA0 100%);
  position: relative;
  overflow: hidden;
}

/* ==================== 左侧品牌展示区 ==================== */
.brand-section {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px;
  position: relative;
  transition: all 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

.brand-section.expanded {
  flex: 1;
}

.brand-content {
  max-width: 500px;
  position: relative;
  z-index: 2;
}

/* 浮动装饰元素 */
.floating-elements {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.emoji-float {
  position: absolute;
  font-size: 3rem;
  animation: float 6s ease-in-out infinite;
  opacity: 0.6;
}

.emoji-1 {
  top: 10%;
  left: 15%;
  animation-delay: 0s;
}

.emoji-2 {
  top: 50%;
  right: 10%;
  animation-delay: 2s;
}

.emoji-3 {
  bottom: 15%;
  left: 20%;
  animation-delay: 4s;
}

@keyframes float {

  0%,
  100% {
    transform: translateY(0px);
  }

  50% {
    transform: translateY(-20px);
  }
}

.bubble-float {
  position: absolute;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  animation: bubble 8s ease-in-out infinite;
}

.bubble-1 {
  width: 100px;
  height: 100px;
  top: 20%;
  right: 20%;
  animation-delay: 0s;
}

.bubble-2 {
  width: 60px;
  height: 60px;
  bottom: 30%;
  left: 15%;
  animation-delay: 3s;
}

.bubble-3 {
  width: 80px;
  height: 80px;
  top: 60%;
  right: 25%;
  animation-delay: 5s;
}

@keyframes bubble {

  0%,
  100% {
    transform: translateY(0px) scale(1);
    opacity: 0.3;
  }

  50% {
    transform: translateY(-30px) scale(1.1);
    opacity: 0.5;
  }
}

/* 品牌视觉内容 */
.brand-visual {
  text-align: center;
  color: white;
}

.logo-circle {
  width: 120px;
  height: 120px;
  margin: 0 auto 30px;
  background: rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(20px);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid rgba(255, 255, 255, 0.3);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  animation: pulse 3s ease-in-out infinite;
}

@keyframes pulse {

  0%,
  100% {
    transform: scale(1);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  }

  50% {
    transform: scale(1.05);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
  }
}

.logo-icon {
  color: white;
}

.brand-title {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 10px;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
  letter-spacing: 1px;
}

.brand-subtitle {
  font-size: 1rem;
  margin-bottom: 40px;
  opacity: 0.9;
  font-weight: 300;
  letter-spacing: 2px;
}

/* 数据可视化装饰 */
.data-decoration {
  display: flex;
  gap: 10px;
  justify-content: center;
  margin-bottom: 30px;
}

.sentiment-bar {
  height: 40px;
  border-radius: 8px;
  animation: grow 2s ease-in-out infinite;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.sentiment-bar.positive {
  width: 60px;
  background: linear-gradient(135deg, #10B981 0%, #34D399 100%);
  animation-delay: 0s;
}

.sentiment-bar.neutral {
  width: 50px;
  background: linear-gradient(135deg, #3B82F6 0%, #60A5FA 100%);
  animation-delay: 0.3s;
}

.sentiment-bar.negative {
  width: 40px;
  background: linear-gradient(135deg, #F59E0B 0%, #F97316 100%);
  animation-delay: 0.6s;
}

@keyframes grow {

  0%,
  100% {
    transform: scaleY(1);
  }

  50% {
    transform: scaleY(1.3);
  }
}

.brand-description {
  font-size: 1rem;
  line-height: 1.8;
  opacity: 0.85;
  max-width: 400px;
  margin: 0 auto;
}

/* 开始按钮 */
.start-action {
  margin-top: 50px;
  text-align: center;
}

.start-btn {
  background: rgba(255, 255, 255, 0.2);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 16px 40px;
  border-radius: 50px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 12px;
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

.start-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  border-color: rgba(255, 255, 255, 0.5);
  transform: translateY(-5px) scale(1.05);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.2);
}

.start-btn:hover svg {
  transform: translateX(5px);
}

.start-btn svg {
  transition: transform 0.3s ease;
}

.hint-text {
  margin-top: 20px;
  font-size: 0.9rem;
  opacity: 0.7;
  animation: pulse-text 2s ease-in-out infinite;
}

@keyframes pulse-text {

  0%,
  100% {
    opacity: 0.7;
  }

  50% {
    opacity: 1;
  }
}

/* 淡入淡出动画 */
.fade-enter-active,
.fade-leave-active {
  transition: all 0.4s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
  transform: translateY(20px);
}

/* 表单滑入动画 */
.slide-form-enter-active {
  animation: slideInRight 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

.slide-form-leave-active {
  animation: slideOutRight 0.5s ease-in-out;
}

@keyframes slideInRight {
  0% {
    transform: translateX(100%);
    opacity: 0;
  }

  100% {
    transform: translateX(0);
    opacity: 1;
  }
}

@keyframes slideOutRight {
  0% {
    transform: translateX(0);
    opacity: 1;
  }

  100% {
    transform: translateX(100%);
    opacity: 0;
  }
}

/* ==================== 右侧表单区 ==================== */
.form-section {
  width: 520px;
  background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: -5px 0 30px rgba(0, 0, 0, 0.15);
  position: relative;
  z-index: 3;
  overflow: hidden;
}

.form-wrapper {
  width: 100%;
  max-width: 380px;
  padding: 50px 40px;
  position: relative;
  z-index: 2;
}

/* 装饰性背景元素 */
.form-bg-decorations {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 1;
  overflow: hidden;
}

.decoration-dot {
  position: absolute;
  border-radius: 50%;
  background: linear-gradient(135deg, #4A90E2 0%, #357ABD 100%);
  opacity: 0.08;
  animation: float-dot 6s ease-in-out infinite;
}

.dot-1 {
  width: 80px;
  height: 80px;
  top: -20px;
  right: -20px;
}

.dot-2 {
  width: 120px;
  height: 120px;
  bottom: 50px;
  left: -40px;
  animation-delay: 2s;
}

.dot-3 {
  width: 60px;
  height: 60px;
  top: 40%;
  right: -10px;
  animation-delay: 4s;
}

@keyframes float-dot {

  0%,
  100% {
    transform: translateY(0) scale(1);
  }

  50% {
    transform: translateY(-20px) scale(1.1);
  }
}

.decoration-line {
  position: absolute;
  height: 2px;
  background: linear-gradient(90deg, transparent, #4A90E2, transparent);
  opacity: 0.1;
  animation: slide-line 4s ease-in-out infinite;
}

.line-1 {
  width: 200px;
  top: 30%;
  left: -100px;
}

.line-2 {
  width: 150px;
  bottom: 20%;
  right: -75px;
  animation-delay: 2s;
}

@keyframes slide-line {

  0%,
  100% {
    transform: translateX(0);
    opacity: 0;
  }

  50% {
    transform: translateX(50px);
    opacity: 0.1;
  }
}

/* Logo */
.form-logo {
  text-align: center;
  margin-bottom: 35px;
}

.logo-wrapper {
  position: relative;
  display: inline-block;
}

.logo {
  width: 70px;
  height: auto;
  position: relative;
  z-index: 2;
  animation: logo-bounce 3s ease-in-out infinite;
}

@keyframes logo-bounce {

  0%,
  100% {
    transform: translateY(0);
  }

  50% {
    transform: translateY(-8px);
  }
}

.logo-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 90px;
  height: 90px;
  background: radial-gradient(circle, rgba(74, 144, 226, 0.3) 0%, transparent 70%);
  border-radius: 50%;
  z-index: 1;
  animation: glow-pulse 2s ease-in-out infinite;
}

@keyframes glow-pulse {

  0%,
  100% {
    transform: translate(-50%, -50%) scale(1);
    opacity: 0.5;
  }

  50% {
    transform: translate(-50%, -50%) scale(1.2);
    opacity: 0.8;
  }
}

/* 标签切换 */
.tab-switch {
  position: relative;
  display: flex;
  background: #F0F3F8;
  border-radius: 12px;
  padding: 5px;
  margin-bottom: 35px;
  box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.06);
}

.tab-slider {
  position: absolute;
  top: 5px;
  left: 5px;
  width: calc(50% - 5px);
  height: calc(100% - 10px);
  background: linear-gradient(135deg, #4A90E2 0%, #5BA3F5 100%);
  border-radius: 8px;
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  box-shadow: 0 3px 12px rgba(74, 144, 226, 0.4);
}

.tab-slider.slide-right {
  left: calc(50%);
}

.tab-btn {
  flex: 1;
  padding: 12px;
  border: none;
  background: transparent;
  font-size: 1rem;
  font-weight: 600;
  color: #8a8f9a;
  cursor: pointer;
  border-radius: 8px;
  transition: all 0.3s ease;
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.tab-btn.active {
  color: white;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.tab-icon {
  font-size: 1.1rem;
  transition: transform 0.3s ease;
}

.tab-btn.active .tab-icon {
  transform: scale(1.2);
}

/* 输入组 */
.input-group {
  position: relative;
  margin-bottom: 20px;
}

.input-wrapper-enhanced {
  position: relative;
}

.input-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #8a8f9a;
  z-index: 3;
  transition: all 0.3s ease;
}

.form-input {
  width: 100%;
  padding: 14px 16px 14px 50px;
  border: 2px solid #E8ECF2;
  border-radius: 12px;
  font-size: 0.95rem;
  color: #2c3e50;
  background: white;
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  box-sizing: border-box;
  position: relative;
  z-index: 2;
}

.form-input::placeholder {
  color: #b8c0cc;
  transition: all 0.3s ease;
}

.form-input:focus {
  outline: none;
  border-color: #4A90E2;
  background: #fafcff;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(74, 144, 226, 0.15);
}

.form-input:focus::placeholder {
  color: #d0d7e0;
  transform: translateX(5px);
}

.form-input:focus+.input-action {
  color: #4A90E2;
}

.input-wrapper-enhanced:focus-within .input-icon {
  color: #4A90E2;
  transform: translateY(-50%) scale(1.1);
}

.input-wrapper-enhanced:focus-within .input-border-glow {
  opacity: 1;
  transform: scale(1);
}

/* 输入框发光边框 */
.input-border-glow {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  border-radius: 12px;
  background: linear-gradient(135deg, #4A90E2, #5BA3F5, #7BB8FF);
  opacity: 0;
  z-index: 1;
  transition: all 0.4s ease;
  transform: scale(0.95);
  filter: blur(8px);
}

.input-action {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #8a8f9a;
  cursor: pointer;
  z-index: 3;
  transition: all 0.3s ease;
  padding: 4px;
  border-radius: 6px;
}

.input-action:hover {
  color: #4A90E2;
  background: rgba(74, 144, 226, 0.1);
}

/* 记住密码 & 忘记密码 */
.form-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.remember-checkbox {
  display: flex;
  align-items: center;
  font-size: 0.9rem;
  color: #666;
  cursor: pointer;
  user-select: none;
}

.remember-checkbox input[type="checkbox"] {
  opacity: 0;
  position: absolute;
  width: 0;
  height: 0;
}

.checkbox-custom {
  width: 16px;
  height: 16px;
  border: 2px solid #C0C4CC;
  border-radius: 4px;
  margin-right: 8px;
  position: relative;
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.remember-checkbox input[type="checkbox"]:checked+.checkbox-custom {
  background: #4A90E2;
  border-color: #4A90E2;
}

.remember-checkbox input[type="checkbox"]:checked+.checkbox-custom::after {
  content: '';
  position: absolute;
  left: 4px;
  top: 1px;
  width: 4px;
  height: 8px;
  border: solid white;
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}

.checkbox-label {
  font-size: 0.9rem;
}

.forgot-link {
  font-size: 0.9rem;
  color: #4A90E2;
  text-decoration: none;
  transition: color 0.2s;
}

.forgot-link:hover {
  color: #357ABD;
}

/* 角色选择 */
.role-selection {
  margin-bottom: 24px;
}

.role-label {
  font-size: 0.9rem;
  color: #606266;
  margin-bottom: 12px;
  font-weight: 500;
}

.role-buttons {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.role-btn {
  padding: 12px;
  background: #F5F7FA;
  border: 2px solid #E4E7ED;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  color: #606266;
}

.role-btn:hover {
  background: #ECF5FF;
  border-color: #B3D8FF;
}

.role-btn.active {
  background: #ECF5FF;
  color: #4A90E2;
  border-color: #4A90E2;
}

.role-icon {
  font-size: 1.1rem;
}

/* 提交按钮 */
.submit-btn {
  width: 100%;
  padding: 16px;
  background: linear-gradient(135deg, #4A90E2 0%, #5BA3F5 50%, #357ABD 100%);
  background-size: 200% 100%;
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 1.05rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  margin-top: 15px;
  letter-spacing: 2px;
  box-shadow: 0 6px 20px rgba(74, 144, 226, 0.35);
  position: relative;
  overflow: hidden;
}

.submit-btn::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  transform: translate(-50%, -50%);
  transition: width 0.6s, height 0.6s;
}

.submit-btn:hover {
  background-position: 100% 0;
  box-shadow: 0 8px 25px rgba(74, 144, 226, 0.5);
  transform: translateY(-3px);
  letter-spacing: 3px;
}

.submit-btn:hover::before {
  width: 300px;
  height: 300px;
}

.submit-btn:active {
  transform: translateY(-1px) scale(0.98);
  box-shadow: 0 4px 15px rgba(74, 144, 226, 0.4);
}

/* 提示信息 */
.alert {
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 16px;
  font-size: 0.9rem;
  display: flex;
  align-items: center;
  gap: 8px;
  animation: slideDown 0.3s ease;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.alert svg {
  flex-shrink: 0;
}

.alert.error {
  background: #FEF0F0;
  color: #F56C6C;
  border: 1px solid #FDE2E2;
}

.alert.success {
  background: #F0F9FF;
  color: #67C23A;
  border: 1px solid #D9ECFF;
}

.alert-fade-enter-active,
.alert-fade-leave-active {
  transition: all 0.3s ease;
}

.alert-fade-enter-from {
  opacity: 0;
  transform: translateY(-10px);
}

.alert-fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

/* 返回按钮 */
.back-to-home {
  width: 100%;
  margin-top: 25px;
  padding: 13px;
  background: linear-gradient(135deg, #f8f9fb 0%, #ffffff 100%);
  border: 2px solid #E8ECF2;
  border-radius: 12px;
  color: #606266;
  font-size: 0.95rem;
  font-weight: 500;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  position: relative;
  overflow: hidden;
}

.back-to-home::before {
  content: '';
  position: absolute;
  top: 50%;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(74, 144, 226, 0.1), transparent);
  transform: translateY(-50%);
  transition: left 0.6s ease;
}

.back-to-home:hover::before {
  left: 100%;
}

.back-to-home:hover {
  background: linear-gradient(135deg, #ECF5FF 0%, #ffffff 100%);
  border-color: #4A90E2;
  color: #4A90E2;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.15);
}

.back-to-home svg {
  transition: transform 0.3s ease;
  position: relative;
  z-index: 2;
}

.back-to-home:hover svg {
  transform: translateX(-5px);
}

.back-to-home span {
  position: relative;
  z-index: 2;
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .brand-section {
    padding: 40px;
  }

  .brand-title {
    font-size: 2rem;
  }

  .form-section {
    width: 480px;
  }

  .form-wrapper {
    max-width: 340px;
  }
}

@media (max-width: 768px) {
  .login-container {
    flex-direction: column;
  }

  .brand-section {
    flex: none !important;
    min-height: 100vh;
    padding: 30px 20px;
  }

  .brand-section.expanded {
    min-height: 100vh;
  }

  .brand-title {
    font-size: 1.8rem;
  }

  .brand-subtitle {
    font-size: 0.9rem;
  }

  .logo-circle {
    width: 100px;
    height: 100px;
  }

  .emoji-float {
    font-size: 2rem;
  }

  .form-section {
    width: 100%;
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    z-index: 100;
  }

  .form-wrapper {
    max-width: 100%;
    height: 100%;
    overflow-y: auto;
  }

  .role-buttons {
    grid-template-columns: 1fr;
  }

  /* 移动端动画调整 */
  @keyframes slideInRight {
    0% {
      transform: translateY(100%);
      opacity: 0;
    }

    100% {
      transform: translateY(0);
      opacity: 1;
    }
  }

  @keyframes slideOutRight {
    0% {
      transform: translateY(0);
      opacity: 1;
    }

    100% {
      transform: translateY(100%);
      opacity: 0;
    }
  }
}

@media (max-width: 480px) {
  .brand-title {
    font-size: 1.5rem;
  }

  .data-decoration {
    transform: scale(0.8);
  }

  .form-wrapper {
    padding: 30px 20px;
  }

  .start-btn {
    padding: 14px 32px;
    font-size: 1rem;
  }
}

</style>