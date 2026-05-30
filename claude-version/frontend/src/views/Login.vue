<template>
  <n-config-provider :theme="isDark ? darkTheme : null">
    <div class="login-wrapper">
      <div class="login-bg"></div>
      <div class="login-card">
        <div class="login-brand">
          <div class="login-icon">⛽</div>
          <h1 class="login-title">加油站信息采集系统</h1>
          <p class="login-subtitle">Station Data Collection Platform</p>
        </div>
        <n-form ref="formRef" :model="form" :rules="rules" @keyup.enter="handleLogin">
          <n-form-item path="username">
            <n-input v-model:value="form.username" placeholder="用户名" size="large">
              <template #prefix><n-icon><PersonOutlined /></n-icon></template>
            </n-input>
          </n-form-item>
          <n-form-item path="password">
            <n-input v-model:value="form.password" type="password" show-password-on="click" placeholder="密码" size="large">
              <template #prefix><n-icon><LockOutlined /></n-icon></template>
            </n-input>
          </n-form-item>
          <n-form-item>
            <n-button type="primary" block :loading="loading" @click="handleLogin" size="large" round>
              {{ loading ? '登录中...' : '登 录' }}
            </n-button>
          </n-form-item>
        </n-form>
        <transition name="fade">
          <div v-if="error" class="login-error">
            <n-icon><WarningFilled /></n-icon>
            {{ error }}
          </div>
        </transition>
        <div class="login-footer">v1.0 · 内部使用</div>
      </div>
    </div>
  </n-config-provider>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { darkTheme, useMessage } from 'naive-ui'
import { PersonOutlined, LockOutlined, WarningFilled } from '@vicons/material'

const router = useRouter()
const authStore = useAuthStore()
const message = useMessage()

const isDark = ref(localStorage.getItem('theme') === 'dark')
const loading = ref(false)
const error = ref('')
const form = ref({ username: '', password: '' })
const formRef = ref(null)

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
}

async function handleLogin() {
  loading.value = true
  error.value = ''
  try {
    await authStore.login(form.value.username, form.value.password)
    message.success('登录成功')
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.detail || '用户名或密码错误'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-wrapper {
  position: fixed;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.login-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
  z-index: 0;
}

.login-bg::before {
  content: '';
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 20% 50%, rgba(72, 120, 255, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 20%, rgba(120, 72, 255, 0.12) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 80%, rgba(0, 200, 255, 0.08) 0%, transparent 50%);
}

.login-card {
  position: relative;
  z-index: 1;
  width: 400px;
  padding: 40px 36px 28px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.3),
    0 0 0 1px rgba(255, 255, 255, 0.1);
  animation: cardIn 0.5s ease-out;
}

@keyframes cardIn {
  from {
    opacity: 0;
    transform: translateY(20px) scale(0.97);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.login-brand {
  text-align: center;
  margin-bottom: 32px;
}

.login-icon {
  font-size: 48px;
  margin-bottom: 12px;
  line-height: 1;
}

.login-title {
  font-size: 20px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 6px;
  letter-spacing: 1px;
}

.login-subtitle {
  font-size: 12px;
  color: #888;
  margin: 0;
  letter-spacing: 2px;
  text-transform: uppercase;
}

.login-error {
  display: flex;
  align-items: center;
  gap: 6px;
  justify-content: center;
  color: #e74c3c;
  font-size: 13px;
  margin-top: 12px;
  padding: 8px 12px;
  background: rgba(231, 76, 60, 0.08);
  border-radius: 8px;
}

.login-footer {
  text-align: center;
  margin-top: 24px;
  font-size: 11px;
  color: #aaa;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
