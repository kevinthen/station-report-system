<template>
  <n-config-provider :theme="theme">
    <n-loading-bar-provider>
      <n-message-provider>
        <n-layout has-sider style="height: 100vh">
          <n-layout-sider
            bordered
            collapse-mode="width"
            :collapsed-width="64"
            :width="220"
            :collapsed="collapsed"
            show-trigger
            @collapse="collapsed = true"
            @expand="collapsed = false"
            style="background: var(--sider-color)"
          >
            <div style="padding: 16px; text-align: center; font-weight: bold; font-size: 14px">
              <n-ellipsis v-if="!collapsed" style="max-width: 180px">
                {{ authStore.isAdmin ? '管理员面板' : authStore.user?.station_name || '站长面板' }}
              </n-ellipsis>
              <n-icon v-else size="24"><Cog24Filled /></n-icon>
            </div>
            <n-menu
              :collapsed="collapsed"
              :collapsed-width="64"
              :collapsed-icon-size="22"
              :options="menuOptions"
              :value="activeKey"
              @update:value="handleMenuClick"
            />
          </n-layout-sider>
          <n-layout>
            <n-layout-header bordered style="padding: 12px 24px; display: flex; justify-content: space-between; align-items: center">
              <div style="font-size: 16px; font-weight: 600">加油站信息采集系统</div>
              <div style="display: flex; align-items: center; gap: 12px">
                <n-button quaternary size="small" @click="toggleTheme">
                  <template #icon>
                    <n-icon><Sunny20Filled v-if="!isDark" /><WeatherMoon20Filled v-else /></n-icon>
                  </template>
                </n-button>
                <n-button quaternary size="small" @click="handleLogout" title="退出登录">
                  <template #icon><n-icon><LogoutFilled /></n-icon></template>
                  退出
                </n-button>
                <n-dropdown trigger="hover" :options="userMenuOptions" @select="handleUserMenu">
                  <n-button quaternary size="small">
                    {{ authStore.user?.display_name || authStore.user?.username }}
                    <template #icon><n-icon><Person20Filled /></n-icon></template>
                  </n-button>
                </n-dropdown>
              </div>
            </n-layout-header>
            <n-layout-content style="padding: 24px; background: var(--body-color); min-height: calc(100vh - 52px)">
              <router-view />
            </n-layout-content>
          </n-layout>
        </n-layout>
      </n-message-provider>
    </n-loading-bar-provider>
  </n-config-provider>
</template>

<script setup>
import { ref, computed, h, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { darkTheme, NIcon, useMessage } from 'naive-ui'
import {
  DashboardFilled,
  SalesFilled,
  InventoryFilled,
  MoneyFilled,
  PeopleFilled,
  ToolFilled,
  OtherFilled,
  AdminFilled,
  StationFilled,
  UserFilled,
  OverviewFilled,
  LogoutFilled,
  LockFilled,
} from '@/components/Icons'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const message = useMessage()

const collapsed = ref(false)
const isDark = ref(localStorage.getItem('theme') === 'dark')
const theme = computed(() => (isDark.value ? darkTheme : null))

function toggleTheme() {
  isDark.value = !isDark.value
  localStorage.setItem('theme', isDark.value ? 'dark' : 'light')
}

const activeKey = computed(() => route.path)

const managerMenus = [
  { label: '仪表盘', key: '/', icon: DashboardFilled },
  { label: '销量日报', key: 'sales-group', icon: SalesFilled, children: [
    { label: '填报', key: '/sales' },
    { label: '历史', key: '/sales/history' },
  ]},
  { label: '库存管理', key: 'inventory-group', icon: InventoryFilled, children: [
    { label: '填报', key: '/inventory' },
    { label: '历史', key: '/inventory/history' },
  ]},
  { label: '价格信息', key: 'prices-group', icon: MoneyFilled, children: [
    { label: '填报', key: '/prices' },
    { label: '历史', key: '/prices/history' },
  ]},
  { label: '考勤排班', key: 'attendance-group', icon: PeopleFilled, children: [
    { label: '填报', key: '/attendance' },
    { label: '历史', key: '/attendance/history' },
  ]},
  { label: '设备报修', key: 'repairs-group', icon: ToolFilled, children: [
    { label: '填报', key: '/repairs' },
    { label: '历史', key: '/repairs/history' },
  ]},
  { label: '其他运营', key: 'other-group', icon: OtherFilled, children: [
    { label: '填报', key: '/other-ops' },
    { label: '历史', key: '/other-ops/history' },
  ]},
]

const adminMenus = [
  { label: '仪表盘', key: '/', icon: DashboardFilled },
  { label: '数据总览', key: '/admin/overview', icon: OverviewFilled },
  { label: '油站管理', key: '/admin/stations', icon: StationFilled },
  { label: '用户管理', key: '/admin/users', icon: UserFilled },
]

const menuOptions = computed(() => {
  if (authStore.isAdmin) return adminMenus.map(m => ({ ...m, icon: () => h(NIcon, null, { default: () => h(m.icon) }) }))
  return managerMenus.map(m => {
    if (m.children) {
      return { ...m, icon: () => h(NIcon, null, { default: () => h(m.icon) }), children: m.children.map(c => ({ label: c.label, key: c.key })) }
    }
    return { ...m, icon: () => h(NIcon, null, { default: () => h(m.icon) }) }
  })
})

function renderIcon(icon) {
  return () => h(NIcon, null, { default: () => h(icon) })
}

const userMenuOptions = computed(() => [
  { label: `角色: ${authStore.user?.role === 'admin' ? '管理员' : '站长'}`, key: 'role', disabled: true },
  { type: 'divider' },
  { label: '退出登录', key: 'logout', icon: renderIcon(LogoutFilled) },
])

function handleUserMenu(key) {
  if (key === 'logout') {
    authStore.logout()
    router.push('/login')
    message.success('已退出登录')
  }
}

function handleMenuClick(key) {
  router.push(key)
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
  message.success('已退出登录')
}

onMounted(() => {
  if (!authStore.user) {
    authStore.fetchUser()
  }
})
</script>
