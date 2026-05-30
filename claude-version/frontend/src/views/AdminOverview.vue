<template>
  <div>
    <n-h2>全局数据概览</n-h2>
    <n-data-table :columns="columns" :data="data" :loading="loading" :bordered="true" :row-key="(r) => r.station_name" />
  </div>
</template>

<script setup>
import { ref, h, onMounted } from 'vue'
import { NTag } from 'naive-ui'
import api from '@/api'

const loading = ref(false)
const data = ref([])

const columns = [
  { title: '油站', key: 'station_name', width: 80, fixed: 'left' },
  {
    title: '最新销量',
    children: [
      { title: '日期', key: 'latest_sales.report_date', width: 100, render(r) { return r.latest_sales?.report_date || '-' } },
      { title: '92#销量', key: 'latest_sales.product_92_volume', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_92_volume) : '-' } },
      { title: '92#金额', key: 'latest_sales.product_92_amount', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_92_amount) : '-' } },
      { title: '95#销量', key: 'latest_sales.product_95_volume', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_95_volume) : '-' } },
      { title: '95#金额', key: 'latest_sales.product_95_amount', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_95_amount) : '-' } },
      { title: '98#销量', key: 'latest_sales.product_98_volume', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_98_volume) : '-' } },
      { title: '98#金额', key: 'latest_sales.product_98_amount', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.product_98_amount) : '-' } },
      { title: '柴油销量', key: 'latest_sales.diesel_volume', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.diesel_volume) : '-' } },
      { title: '柴油金额', key: 'latest_sales.diesel_amount', width: 80, render(r) { return r.latest_sales ? Math.round(r.latest_sales.diesel_amount) : '-' } },
    ]
  },
  {
    title: '最新价格',
    children: [
      { title: '日期', key: 'latest_prices.effective_date', width: 100, render(r) { return r.latest_prices?.effective_date || '-' } },
      { title: '92#', key: 'latest_prices.product_92_price', width: 70, render(r) { return r.latest_prices?.product_92_price ?? '-' } },
      { title: '95#', key: 'latest_prices.product_95_price', width: 70, render(r) { return r.latest_prices?.product_95_price ?? '-' } },
      { title: '98#', key: 'latest_prices.product_98_price', width: 70, render(r) { return r.latest_prices?.product_98_price ?? '-' } },
      { title: '柴油', key: 'latest_prices.diesel_price', width: 70, render(r) { return r.latest_prices?.diesel_price ?? '-' } },
    ]
  },
  {
    title: '其他',
    children: [
      {
        title: '待处理报修', key: 'pending_repairs', width: 100,
        render(r) {
          if (r.pending_repairs > 0) return h(NTag, { type: 'error' }, { default: () => r.pending_repairs })
          return r.pending_repairs || 0
        }
      },
      { title: '今日考勤', key: 'today_attendance_count', width: 80, render(r) { return r.today_attendance_count || 0 } },
    ]
  },
]

async function loadData() {
  loading.value = true
  try {
    const res = await api.get('/admin/overview')
    data.value = res.data
  } catch (e) {
    console.error('加载概览失败', e)
  }
  loading.value = false
}

onMounted(loadData)
</script>
