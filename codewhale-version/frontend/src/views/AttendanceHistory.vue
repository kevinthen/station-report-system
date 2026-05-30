<template>
  <div>
    <n-h2>考勤排班 - 历史</n-h2>
    <n-card>
      <n-space style="margin-bottom: 16px">
        <n-date-picker v-model:value="startDate" type="date" placeholder="开始日期" style="width: 140px" />
        <n-date-picker v-model:value="endDate" type="date" placeholder="结束日期" style="width: 140px" />
        <n-button @click="loadData">查询</n-button>
      </n-space>
      <n-data-table :columns="columns" :data="data" :loading="loading" :bordered="true" :row-key="(r) => r.id" />
    </n-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/api'

const loading = ref(false)
const data = ref([])
const startDate = ref(null)
const endDate = ref(null)

const columns = [
  { title: '日期', key: 'record_date', width: 100 },
  { title: '油站', key: 'station_name', width: 70 },
  { title: '员工姓名', key: 'staff_name', width: 90 },
  { title: '班次', key: 'shift', width: 70 },
  { title: '状态', key: 'status', width: 70 },
  { title: '备注', key: 'notes', ellipsis: { tooltip: true } },
]

function fmt(d) {
  return d ? new Date(d).toISOString().split('T')[0] : undefined
}

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (startDate.value) params.start_date = fmt(startDate.value)
    if (endDate.value) params.end_date = fmt(endDate.value)
    const res = await api.get('/attendance', { params })
    data.value = res.data
  } catch {}
  loading.value = false
}

onMounted(loadData)
</script>
