<template>
  <n-layout position="absolute" has-sider>
    <n-layout-sider
      bordered
      show-trigger="bar"
      collapse-mode="width"
      :collapsed-width="64"
      :width="220"
      :collapsed="collapsed"
      @collapse="collapsed = true"
      @expand="collapsed = false"
      :native-scrollbar="false"
      style="height: 100vh"
    >
      <div style="padding: 16px; text-align: center">
        <n-h3 v-if="!collapsed" style="margin: 0">{{ title }}</n-h3>
        <n-text v-else depth="3">⛽</n-text>
      </div>
      <n-menu
        :collapsed="collapsed"
        :collapsed-width="64"
        :collapsed-icon-size="22"
        :value="activeKey"
        :options="menuOptions"
        @update:value="onMenuSelect"
      />
    </n-layout-sider>
    <n-layout>
      <n-layout-header bordered style="padding: 12px 24px; display: flex; align-items: center; justify-content: space-between">
        <n-h4 style="margin: 0">
          {{ authStore.user?.display_name || authStore.user?.username }}
          <n-tag v-if="authStore.isAdmin" type="info" size="small" style="margin-left: 8px">管理员</n-tag>
          <n-tag v-else type="success" size="small" style="margin-left: 8px">{{ authStore.user?.station_name }}</n-tag>
        </n-h4>
        <n-button quaternary @click="handleLogout">退出登录</n-button>
      </n-layout-header>
      <n-layout-content style="padding: 24px; min-height: calc(100vh - 52px)">
        <router-view />
      </n-layout-content>
    </n-layout>
  </n-layout>
</template>

<script setup>
import { ref, computed, h } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { NIcon } from 'naive-ui'
import {
  DashboardOutlined,
  ShoppingCartOutlined,
  DropboxOutlined,
  DollarOutlined,
  TeamOutlined,
  ToolOutlined,
  AppstoreOutlined,
  SettingOutlined,
  UserOutlined,
  BarChartOutlined,
  ScheduleOutlined,
} from '@vicons/antd'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const router = useRouter()
const route = useRoute()

const collapsed = ref(false)
const title = ref('加油站系统')

function icon(component) {
  return () => h(NIcon, null, { default: () => h(component) })
}

const managerMenus = [
  { label: '仪表盘', key: '/', icon: icon(DashboardOutlined) },
  { label: '销量日报', key: '/sales', icon: icon(ShoppingCartOutlined), children: [
    { label: '填报', key: '/sales' },
    { label: '历史', key: '/sales/history' },
  ]},
  { label: '库存管理', key: '/inventory', icon: icon(DropboxOutlined), children: [
    { label: '填报', key: '/inventory' },
    { label: '历史', key: '/inventory/history' },
  ]},
  { label: '价格信息', key: '/prices', icon: icon(DollarOutlined), children: [
    { label: '填报', key: '/prices' },
    { label: '历史', key: '/prices/history' },
  ]},
  { label: '考勤排班', key: '/attendance', icon: icon(ScheduleOutlined), children: [
    { label: '填报', key: '/attendance' },
    { label: '历史', key: '/attendance/history' },
  ]},
  { label: '设备报修', key: '/repairs', icon: icon(ToolOutlined), children: [
    { label: '填报', key: '/repairs' },
    { label: '历史', key: '/repairs/history' },
  ]},
  { label: '其他运营', key: '/other-ops', icon: icon(AppstoreOutlined), children: [
    { label: '填报', key: '/other-ops' },
    { label: '历史', key: '/other-ops/history' },
  ]},
]

const adminMenus = [
  { label: '仪表盘', key: '/', icon: icon(DashboardOutlined) },
  { label: '数据总览', key: '/admin/overview', icon: icon(BarChartOutlined) },
  { label: '油站管理', key: '/admin/stations', icon: icon(SettingOutlined) },
  { label: '用户管理', key: '/admin/users', icon: icon(UserOutlined) },
  ...managerMenus.slice(1),
]

const menuOptions = computed(() => {
  return authStore.isAdmin ? adminMenus : managerMenus
})

const activeKey = computed(() => {
  return route.path
})

function onMenuSelect(key) {
  router.push(key)
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>
