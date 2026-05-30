<template>
  <div>
    <n-h2>销量日报 - 历史</n-h2>
    <n-card>
      <n-space style="margin-bottom: 16px">
        <n-date-picker v-if="authStore.isAdmin" v-model:value="filterStation" type="date" placeholder="选择油站" style="width: 200px" />
        <n-date-picker v-model:value="startDate" type="date" placeholder="开始日期" style="width: 140px" />
        <n-date-picker v-model:value="endDate" type="date" placeholder="结束日期" style="width: 140px" />
        <n-button @click="loadData">查询</n-button>
      </n-space>
      <n-data-table :columns="columns" :data="data" :loading="loading" :bordered="true" :row-key="(r) => r.id" />
    </n-card>
  </div>
</template>

<script setup>
import { ref, h, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/api'

const authStore = useAuthStore()
const loading = ref(false)
const data = ref([])
const startDate = ref(null)
const endDate = ref(null)
const filterStation = ref(null)

const columns = [
  { title: '日期', key: 'report_date', width: 100 },
  { title: '油站', key: 'station_name', width: 80 },
  { title: '92# 销量', key: 'product_92_volume', width: 90 },
  { title: '92# 金额', key: 'product_92_amount', width: 90 },
  { title: '95# 销量', key: 'product_95_volume', width: 90 },
  { title: '95# 金额', key: 'product_95_amount', width: 90 },
  { title: '98# 销量', key: 'product_98_volume', width: 90 },
  { title: '98# 金额', key: 'product_98_amount', width: 90 },
  { title: '柴油销量', key: 'diesel_volume', width: 90 },
  { title: '柴油金额', key: 'diesel_amount', width: 90 },
  { title: '备注', key: 'notes', ellipsis: { tooltip: true } },
]

function fmt(d) {
  return d ? new Date(d).toISOString().split('T')[0] : undefined
}

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (authStore.isAdmin && filterStation.value) params.station_id = filterStation.value
    if (startDate.value) params.start_date = fmt(startDate.value)
    if (endDate.value) params.end_date = fmt(endDate.value)
    const res = await api.get('/sales', { params })
    data.value = res.data
  } catch {}
  loading.value = false
}

onMounted(loadData)
</script>
