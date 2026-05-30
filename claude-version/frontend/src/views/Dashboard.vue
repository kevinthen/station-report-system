<template>
  <div class="dashboard">
    <!-- 欢迎横幅 -->
    <n-card class="welcome-card" :bordered="false">
      <div class="welcome-content">
        <div class="welcome-text">
          <h2>欢迎回来，{{ authStore.user?.display_name || authStore.user?.username }}</h2>
          <p v-if="authStore.isAdmin">你是系统管理员，可以管理所有油站和用户数据</p>
          <p v-else>你的油站：<strong>{{ authStore.user?.station_name }}</strong> · 角色：站长</p>
        </div>
        <div class="welcome-emoji">⛽</div>
      </div>
    </n-card>

    <!-- 快速入口 -->
    <n-card title="快速入口" class="section-card" :bordered="false">
      <n-grid :cols="authStore.isAdmin ? 3 : 6" :x-gap="12" :y-gap="12">
        <n-grid-item v-for="item in navItems" :key="item.path">
          <n-card
            class="nav-card"
            hoverable
            @click="router.push(item.path)"
            size="small"
            :bordered="false"
          >
            <div class="nav-card-inner">
              <div class="nav-icon" :style="{ background: item.color + '18', color: item.color }">
                {{ item.icon }}
              </div>
              <span class="nav-label">{{ item.label }}</span>
            </div>
          </n-card>
        </n-grid-item>
      </n-grid>
    </n-card>

    <!-- 站长信息卡片 -->
    <n-card v-if="authStore.isManager" class="section-card" :bordered="false">
      <n-grid :cols="4" :x-gap="16">
        <n-grid-item>
          <div class="stat-card">
            <div class="stat-value">--</div>
            <div class="stat-label">本月填报次数</div>
          </div>
        </n-grid-item>
        <n-grid-item>
          <div class="stat-card">
            <div class="stat-value">--</div>
            <div class="stat-label">今日销量</div>
          </div>
        </n-grid-item>
        <n-grid-item>
          <div class="stat-card">
            <div class="stat-value">--</div>
            <div class="stat-label">待处理报修</div>
          </div>
        </n-grid-item>
        <n-grid-item>
          <div class="stat-card">
            <div class="stat-value">--</div>
            <div class="stat-label">今日考勤</div>
          </div>
        </n-grid-item>
      </n-grid>
    </n-card>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

onMounted(() => {
  if (!authStore.user) authStore.fetchUser()
})

const navItems = computed(() => {
  if (authStore.isAdmin) {
    return [
      { label: '数据总览', path: '/admin/overview', icon: '📊', color: '#4870ff' },
      { label: '油站管理', path: '/admin/stations', icon: '⛽', color: '#f59e0b' },
      { label: '用户管理', path: '/admin/users', icon: '👥', color: '#10b981' },
    ]
  }
  return [
    { label: '销量日报', path: '/sales', icon: '📈', color: '#4870ff' },
    { label: '库存管理', path: '/inventory', icon: '📦', color: '#f59e0b' },
    { label: '价格信息', path: '/prices', icon: '💰', color: '#10b981' },
    { label: '考勤排班', path: '/attendance', icon: '👤', color: '#8b5cf6' },
    { label: '设备报修', path: '/repairs', icon: '🔧', color: '#ef4444' },
    { label: '其他运营', path: '/other-ops', icon: '📋', color: '#06b6d4' },
  ]
})
</script>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.welcome-card {
  background: linear-gradient(135deg, #4870ff 0%, #7c3aed 100%) !important;
  border-radius: 12px !important;
  overflow: hidden;
}

.welcome-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.welcome-text h2 {
  margin: 0 0 4px;
  font-size: 20px;
  font-weight: 600;
  color: #fff;
}

.welcome-text p {
  margin: 0;
  font-size: 13px;
  color: rgba(255, 255, 255, 0.85);
}

.welcome-emoji {
  font-size: 56px;
  opacity: 0.3;
  line-height: 1;
}

.section-card {
  border-radius: 12px !important;
  background: var(--card-color);
  border: 1px solid var(--border-color) !important;
}

.nav-card {
  border-radius: 10px !important;
  cursor: pointer;
  transition: all 0.2s ease;
  background: var(--card-color);
}

.nav-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.nav-card-inner {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding: 8px 0;
}

.nav-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
  transition: transform 0.2s;
}

.nav-card:hover .nav-icon {
  transform: scale(1.1);
}

.nav-label {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-color);
}

.stat-card {
  text-align: center;
  padding: 16px;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--primary-color);
  line-height: 1.2;
}

.stat-label {
  font-size: 12px;
  color: #888;
  margin-top: 4px;
}
</style>
