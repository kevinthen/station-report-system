<template>
  <div>
    <n-h2>库存历史</n-h2>
    <n-card>
      <n-space style="margin-bottom: 12px">
        <n-date-picker v-model:value="filters.startDate" type="date" placeholder="开始日期" clearable style="width: 160px" />
        <n-date-picker v-model:value="filters.endDate" type="date" placeholder="结束日期" clearable style="width: 160px" />
        <n-button @click="loadData">查询</n-button>
      </n-space>
      <n-data-table :columns="columns" :data="data" :loading="loading" :pagination="{ pageSize: 20 }" striped />
    </n-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useMessage } from 'naive-ui'
import { format } from 'date-fns'
import api from '@/api'

const message = useMessage()
const loading = ref(false)
const data = ref([])
const filters = ref({ startDate: null, endDate: null })

const columns = [
  { title: '日期', key: 'record_date', width: 120 },
  { title: '油站', key: 'station_name' },
  { title: '油罐', key: 'tank_no' },
  { title: '油品', key: 'product_type' },
  { title: '液位(cm)', key: 'tank_level', width: 100 },
  { title: '库存(升)', key: 'stock_volume', width: 100 },
  { title: '油温(℃)', key: 'temperature', width: 90 },
  { title: '备注', key: 'notes', ellipsis: { tooltip: true } },
]

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.startDate) params.start_date = format(new Date(filters.value.startDate), 'yyyy-MM-dd')
    if (filters.value.endDate) params.end_date = format(new Date(filters.value.endDate), 'yyyy-MM-dd')
    const res = await api.get('/inventory', { params })
    data.value = res.data.map(r => ({ ...r, tank_level: Math.round(r.tank_level), stock_volume: Math.round(r.stock_volume), temperature: Math.round(r.temperature * 10) / 10 }))
  } catch (e) {
    message.error('加载失败')
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>
