<template>
  <div>
    <n-h2 style="margin-bottom: 16px">
      <n-icon size="24" color="#4870ff"><HistoryOutlined /></n-icon>
      销量日报历史
    </n-h2>
    <n-card :bordered="true" class="history-card">
      <n-space style="margin-bottom: 16px" align="center">
        <n-date-picker v-model:value="filters.startDate" type="date" placeholder="开始日期" clearable style="width: 160px" />
        <span style="color: #888">至</span>
        <n-date-picker v-model:value="filters.endDate" type="date" placeholder="结束日期" clearable style="width: 160px" />
        <n-button type="primary" @click="loadData" ghost>
          <template #icon><n-icon><SearchOutlined /></n-icon></template>
          查询
        </n-button>
        <n-button @click="resetFilters" quaternary size="small">重置</n-button>
      </n-space>

      <n-data-table
        :columns="columns"
        :data="data"
        :loading="loading"
        :pagination="{ pageSize: 20, pageSizes: [10, 20, 50] }"
        :bordered="false"
        :single-line="false"
        striped
        size="small"
        class="data-table"
      />

      <n-empty v-if="!loading && data.length === 0" description="暂无数据" style="margin: 40px 0" />
    </n-card>
  </div>
</template>

<script setup>
import { ref, h, onMounted } from 'vue'
import { useMessage } from 'naive-ui'
import { format } from 'date-fns'
import { HistoryOutlined, SearchOutlined } from '@vicons/material'
import api from '@/api'

const message = useMessage()
const loading = ref(false)
const data = ref([])
const filters = ref({ startDate: null, endDate: null })

const columns = [
  { title: '日期', key: 'report_date', width: 120, render: (r) => r.report_date, sorter: (a, b) => a.report_date.localeCompare(b.report_date), defaultSortOrder: 'descend' },
  { title: '油站', key: 'station_name', width: 80, fixed: 'left' },
  {
    title: '92# 汽油',
    children: [
      { title: '升', key: 'product_92_volume', width: 80, align: 'right' },
      { title: '元', key: 'product_92_amount', width: 80, align: 'right' },
    ],
  },
  {
    title: '95# 汽油',
    children: [
      { title: '升', key: 'product_95_volume', width: 80, align: 'right' },
      { title: '元', key: 'product_95_amount', width: 80, align: 'right' },
    ],
  },
  {
    title: '98# 汽油',
    children: [
      { title: '升', key: 'product_98_volume', width: 80, align: 'right' },
      { title: '元', key: 'product_98_amount', width: 80, align: 'right' },
    ],
  },
  {
    title: '柴油',
    children: [
      { title: '升', key: 'diesel_volume', width: 80, align: 'right' },
      { title: '元', key: 'diesel_amount', width: 80, align: 'right' },
    ],
  },
  { title: '备注', key: 'notes', ellipsis: { tooltip: true }, width: 150 },
]

function formatDate(d) {
  if (!d) return null
  return format(new Date(d), 'yyyy-MM-dd')
}

function resetFilters() {
  filters.value = { startDate: null, endDate: null }
  loadData()
}

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.startDate) params.start_date = formatDate(filters.value.startDate)
    if (filters.value.endDate) params.end_date = formatDate(filters.value.endDate)
    const res = await api.get('/sales', { params })
    data.value = res.data.map(r => ({
      ...r,
      product_92_volume: Math.round(r.product_92_volume),
      product_92_amount: Math.round(r.product_92_amount),
      product_95_volume: Math.round(r.product_95_volume),
      product_95_amount: Math.round(r.product_95_amount),
      product_98_volume: Math.round(r.product_98_volume),
      product_98_amount: Math.round(r.product_98_amount),
      diesel_volume: Math.round(r.diesel_volume),
      diesel_amount: Math.round(r.diesel_amount),
    }))
  } catch (e) {
    message.error('加载失败')
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>

<style scoped>
.history-card {
  border-radius: 12px !important;
}

.data-table {
  margin-top: 8px;
}
</style>
