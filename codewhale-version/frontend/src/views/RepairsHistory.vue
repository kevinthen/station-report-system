<template>
  <div>
    <n-h2>设备报修 - 历史</n-h2>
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
import { ref, h, onMounted } from 'vue'
import { NTag } from 'naive-ui'
import api from '@/api'

const loading = ref(false)
const data = ref([])
const startDate = ref(null)
const endDate = ref(null)

const columns = [
  { title: '日期', key: 'report_date', width: 100 },
  { title: '油站', key: 'station_name', width: 70 },
  { title: '设备', key: 'equipment', width: 100 },
  { title: '故障描述', key: 'issue_description', ellipsis: { tooltip: true } },
  {
    title: '紧急程度', key: 'severity', width: 80,
    render(row) {
      const type = row.severity === '紧急' ? 'error' : row.severity === '普通' ? 'warning' : 'default'
      return h(NTag, { type }, { default: () => row.severity })
    }
  },
  {
    title: '状态', key: 'status', width: 80,
    render(row) {
      const type = row.status === '待处理' ? 'error' : row.status === '处理中' ? 'warning' : 'success'
      return h(NTag, { type }, { default: () => row.status })
    }
  },
  { title: '处理结果', key: 'resolution', ellipsis: { tooltip: true } },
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
    const res = await api.get('/repairs', { params })
    data.value = res.data
  } catch {}
  loading.value = false
}

onMounted(loadData)
</script>
