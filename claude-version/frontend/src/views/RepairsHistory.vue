<template>
  <div>
    <n-h2>报修历史</n-h2>
    <n-card>
      <n-space style="margin-bottom: 12px">
        <n-date-picker v-model:value="filters.startDate" type="date" placeholder="开始日期" clearable style="width: 160px" />
        <n-date-picker v-model:value="filters.endDate" type="date" placeholder="结束日期" clearable style="width: 160px" />
        <n-select v-model:value="filters.status" :options="statusOptions" placeholder="状态" clearable style="width: 130px" />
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
const filters = ref({ startDate: null, endDate: null, status: null })

const statusOptions = [
  { label: '待处理', value: '待处理' },
  { label: '处理中', value: '处理中' },
  { label: '已完成', value: '已完成' },
]

const columns = [
  { title: '日期', key: 'report_date', width: 120 },
  { title: '油站', key: 'station_name' },
  { title: '设备', key: 'equipment', ellipsis: { tooltip: true } },
  { title: '故障描述', key: 'issue_description', ellipsis: { tooltip: true } },
  { title: '紧急程度', key: 'severity', width: 100,
    render: (r) => ({ 紧急: { type: 'error', text: '紧急' }, 普通: { type: 'warning', text: '普通' }, 低: { type: 'info', text: '低' } }[r.severity]?.text || r.severity)
  },
  { title: '状态', key: 'status', width: 100 },
  { title: '处理结果', key: 'resolution', ellipsis: { tooltip: true } },
]

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.startDate) params.start_date = format(new Date(filters.value.startDate), 'yyyy-MM-dd')
    if (filters.value.endDate) params.end_date = format(new Date(filters.value.endDate), 'yyyy-MM-dd')
    if (filters.value.status) params.status = filters.value.status
    const res = await api.get('/repairs', { params })
    data.value = res.data
  } catch (e) {
    message.error('加载失败')
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>
