<template>
  <div>
    <n-h2>价格信息 - 历史</n-h2>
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
import { useAuthStore } from '@/stores/auth'
import api from '@/api'

const authStore = useAuthStore()
const loading = ref(false)
const data = ref([])
const startDate = ref(null)
const endDate = ref(null)

const columns = [
  { title: '日期', key: 'effective_date', width: 100 },
  { title: '油站', key: 'station_name', width: 70 },
  { title: '92#挂牌', key: 'product_92_price', width: 80 },
  { title: '92#促销', key: 'product_92_promo', width: 80 },
  { title: '95#挂牌', key: 'product_95_price', width: 80 },
  { title: '95#促销', key: 'product_95_promo', width: 80 },
  { title: '98#挂牌', key: 'product_98_price', width: 80 },
  { title: '98#促销', key: 'product_98_promo', width: 80 },
  { title: '柴油挂牌', key: 'diesel_price', width: 80 },
  { title: '柴油促销', key: 'diesel_promo', width: 80 },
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
    const res = await api.get('/prices', { params })
    data.value = res.data
  } catch {}
  loading.value = false
}

onMounted(loadData)
</script>
