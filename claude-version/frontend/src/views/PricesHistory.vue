<template>
  <div>
    <n-h2>价格信息历史</n-h2>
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
  { title: '日期', key: 'effective_date', width: 120 },
  { title: '油站', key: 'station_name' },
  { title: '92# 价', key: 'product_92_price', width: 80 },
  { title: '92# 促', key: 'product_92_promo', width: 80 },
  { title: '95# 价', key: 'product_95_price', width: 80 },
  { title: '95# 促', key: 'product_95_promo', width: 80 },
  { title: '98# 价', key: 'product_98_price', width: 80 },
  { title: '98# 促', key: 'product_98_promo', width: 80 },
  { title: '柴油价', key: 'diesel_price', width: 80 },
  { title: '柴油促', key: 'diesel_promo', width: 80 },
]

async function loadData() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.startDate) params.start_date = format(new Date(filters.value.startDate), 'yyyy-MM-dd')
    if (filters.value.endDate) params.end_date = format(new Date(filters.value.endDate), 'yyyy-MM-dd')
    const res = await api.get('/prices', { params })
    data.value = res.data.map(r => ({
      ...r,
      product_92_price: r.product_92_price ? Math.round(r.product_92_price * 100) / 100 : 0,
      product_92_promo: r.product_92_promo ? Math.round(r.product_92_promo * 100) / 100 : '-',
      product_95_price: r.product_95_price ? Math.round(r.product_95_price * 100) / 100 : 0,
      product_95_promo: r.product_95_promo ? Math.round(r.product_95_promo * 100) / 100 : '-',
      product_98_price: r.product_98_price ? Math.round(r.product_98_price * 100) / 100 : 0,
      product_98_promo: r.product_98_promo ? Math.round(r.product_98_promo * 100) / 100 : '-',
      diesel_price: r.diesel_price ? Math.round(r.diesel_price * 100) / 100 : 0,
      diesel_promo: r.diesel_promo ? Math.round(r.diesel_promo * 100) / 100 : '-',
    }))
  } catch (e) {
    message.error('加载失败')
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>
