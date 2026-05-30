<template>
  <div>
    <n-h2>运营数据历史</n-h2>
    <n-card>
      <n-space style="margin-bottom: 12px">
        <n-date-picker v-model:value="filters.startDate" type="date" placeholder="开始日期" clearable style="width: 160px" />
        <n-date-picker v-model:value="filters.endDate" type="date" placeholder="结束日期" clearable style="width: 160px" />
        <n-select v-model:value="filters.category" :options="catOptions" placeholder="类别" clearable style="width: 120px" />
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
const filters = ref({ startDate: null, endDate: null, category: null })

const catOptions = [
  { label: '便利店', value: '便利店' },
  { label: '洗车', value: '洗车' },
  { label: '其他', value: '其他' },
]

const columns = [
  { title: '日期', key: 'record_date', width: 120 },
  { title: '油站', key: 'station_name' },
  { title: '类别', key: 'category', width: 80 },
  { title: '项目', key: 'item_name', ellipsis: { tooltip: true } },
  { title: '金额(元)', key: 'amount', width: 100 },
  { title: '数量', key: 'quantity', width: 80 },
  { title: '备注', key: 'notes', ellipsis: { tooltip: true } },
]

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.startDate) params.start_date = format(new Date(filters.value.startDate), 'yyyy-MM-dd')
    if (filters.value.endDate) params.end_date = format(new Date(filters.value.endDate), 'yyyy-MM-dd')
    if (filters.value.category) params.category = filters.value.category
    const res = await api.get('/other-ops', { params })
    data.value = res.data.map(r => ({ ...r, amount: Math.round(r.amount) }))
  } catch (e) {
    message.error('加载失败')
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>
