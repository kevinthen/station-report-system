<template>
  <n-message-provider>
    <n-dialog-provider>
      <n-notification-provider>
        <router-view />
      </n-notification-provider>
    </n-dialog-provider>
  </n-message-provider>
</template>

<script setup>
import { darkTheme } from 'naive-ui'
import { useAuthStore } from '@/stores/auth'
import { ref, computed, watch } from 'vue'

const authStore = useAuthStore()
const isDark = ref(localStorage.getItem('theme') === 'dark')

const theme = computed(() => (isDark.value ? darkTheme : null))

watch(isDark, (val) => {
  localStorage.setItem('theme', val ? 'dark' : 'light')
})
</script>
