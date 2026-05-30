<template>
  <div>
    <n-h2 style="margin-bottom: 16px">
      <n-icon size="24" color="#4870ff"><BarChartOutlined /></n-icon>
      销量日报填报
    </n-h2>
    <n-card :bordered="true" class="report-card">
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-grid :cols="2" :x-gap="24">
          <n-grid-item>
            <n-form-item label="日期" path="report_date">
              <n-date-picker v-model:value="form.report_date" type="date" clearable style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" label-field="label" value-field="id" placeholder="请选择油站" />
            </n-form-item>
          </n-grid-item>
        </n-grid>

        <n-divider title-position="left">92# 汽油</n-divider>
        <n-grid :cols="2" :x-gap="24">
          <n-grid-item>
            <n-form-item label="销量（升）" path="product_92_volume">
              <n-input-number v-model:value="form.product_92_volume" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="金额（元）" path="product_92_amount">
              <n-input-number v-model:value="form.product_92_amount" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
        </n-grid>

        <n-divider title-position="left">95# 汽油</n-divider>
        <n-grid :cols="2" :x-gap="24">
          <n-grid-item>
            <n-form-item label="销量（升）">
              <n-input-number v-model:value="form.product_95_volume" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="金额（元）">
              <n-input-number v-model:value="form.product_95_amount" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
        </n-grid>

        <n-divider title-position="left">98# 汽油</n-divider>
        <n-grid :cols="2" :x-gap="24">
          <n-grid-item>
            <n-form-item label="销量（升）">
              <n-input-number v-model:value="form.product_98_volume" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="金额（元）">
              <n-input-number v-model:value="form.product_98_amount" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
        </n-grid>

        <n-divider title-position="left">柴油</n-divider>
        <n-grid :cols="2" :x-gap="24">
          <n-grid-item>
            <n-form-item label="销量（升）">
              <n-input-number v-model:value="form.diesel_volume" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="金额（元）">
              <n-input-number v-model:value="form.diesel_amount" :min="0" placeholder="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
        </n-grid>

        <n-divider />
        <n-form-item label="备注">
          <n-input v-model:value="form.notes" type="textarea" rows="2" placeholder="备注信息（可选）" />
        </n-form-item>

        <n-space justify="center" style="margin-top: 24px">
          <n-button type="primary" :loading="loading" @click="handleSubmit" size="large" round>
            <template #icon><n-icon><CheckCircleOutlined /></n-icon></template>
            提交
          </n-button>
          <n-button @click="resetForm" size="large" round>重置</n-button>
        </n-space>
      </n-form>
    </n-card>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { useMessage } from 'naive-ui'
import { useAuthStore } from '@/stores/auth'
import { BarChartOutlined, CheckCircleOutlined } from '@vicons/material'
import api from '@/api'

const authStore = useAuthStore()
const message = useMessage()
const formRef = ref(null)
const loading = ref(false)
const stations = ref([])

const form = reactive({
  station_id: authStore.user?.station_id || null,
  report_date: Date.now(),
  product_92_volume: null,
  product_92_amount: null,
  product_95_volume: null,
  product_95_amount: null,
  product_98_volume: null,
  product_98_amount: null,
  diesel_volume: null,
  diesel_amount: null,
  notes: '',
})

const rules = {
  report_date: { required: true, message: '请选择日期', trigger: 'blur' },
}

onMounted(async () => {
  if (authStore.isAdmin) {
    try {
      const res = await api.get('/stations')
      stations.value = res.data.map(s => ({ label: s.name, value: s.id }))
    } catch {}
  }
})

function toNum(v) {
  return v === null || v === undefined ? 0 : Number(v)
}

async function handleSubmit() {
  loading.value = true
  try {
    const d = new Date(form.report_date)
    const payload = {
      station_id: form.station_id,
      report_date: d.toISOString().split('T')[0],
      product_92_volume: toNum(form.product_92_volume),
      product_92_amount: toNum(form.product_92_amount),
      product_95_volume: toNum(form.product_95_volume),
      product_95_amount: toNum(form.product_95_amount),
      product_98_volume: toNum(form.product_98_volume),
      product_98_amount: toNum(form.product_98_amount),
      diesel_volume: toNum(form.diesel_volume),
      diesel_amount: toNum(form.diesel_amount),
      notes: form.notes || '',
    }
    await api.post('/sales', payload)
    message.success('提交成功')
    resetForm()
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}

function resetForm() {
  form.product_92_volume = null
  form.product_92_amount = null
  form.product_95_volume = null
  form.product_95_amount = null
  form.product_98_volume = null
  form.product_98_amount = null
  form.diesel_volume = null
  form.diesel_amount = null
  form.notes = ''
  form.report_date = Date.now()
}
</script>

<style scoped>
.report-card {
  border-radius: 12px !important;
}
</style>
