<template>
  <div>
    <n-h2>销量日报 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules" label-placement="left" label-width="120px">
        <n-grid :cols="2" :x-gap="16">
          <n-gi>
            <n-form-item label="日期" path="report_date">
              <n-date-picker v-model:value="form.report_date" type="date" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" label-field="label" value-field="id" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="92# 销量(升)" path="product_92_volume">
              <n-input-number v-model:value="form.product_92_volume" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="92# 金额(元)" path="product_92_amount">
              <n-input-number v-model:value="form.product_92_amount" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="95# 销量(升)">
              <n-input-number v-model:value="form.product_95_volume" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="95# 金额(元)">
              <n-input-number v-model:value="form.product_95_amount" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="98# 销量(升)">
              <n-input-number v-model:value="form.product_98_volume" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="98# 金额(元)">
              <n-input-number v-model:value="form.product_98_amount" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="柴油销量(升)">
              <n-input-number v-model:value="form.diesel_volume" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="柴油金额(元)">
              <n-input-number v-model:value="form.diesel_amount" :min="0" placeholder="0" />
            </n-form-item>
          </n-gi>
          <n-gi span="2">
            <n-form-item label="备注">
              <n-input v-model:value="form.notes" type="textarea" rows="2" />
            </n-form-item>
          </n-gi>
        </n-grid>
        <n-button type="primary" :loading="submitting" @click="handleSubmit">提交</n-button>
      </n-form>
    </n-card>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useMessage } from 'naive-ui'
import { useAuthStore } from '@/stores/auth'
import api from '@/api'
import { getTodayTimestamp, stationsOptions } from '@/utils'

const authStore = useAuthStore()
const message = useMessage()
const formRef = ref(null)
const submitting = ref(false)
const stations = ref([])

const form = reactive({
  station_id: authStore.user?.station_id || null,
  report_date: getTodayTimestamp(),
  product_92_volume: 0,
  product_92_amount: 0,
  product_95_volume: 0,
  product_95_amount: 0,
  product_98_volume: 0,
  product_98_amount: 0,
  diesel_volume: 0,
  diesel_amount: 0,
  notes: '',
})

const rules = {
  report_date: { required: true, message: '请选择日期', trigger: 'blur' },
  product_92_volume: { required: true, type: 'number', message: '请输入', trigger: 'blur' },
  product_92_amount: { required: true, type: 'number', message: '请输入', trigger: 'blur' },
}

onMounted(async () => {
  if (authStore.isAdmin) {
    stations.value = await stationsOptions()
  }
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, report_date: formatDate(form.report_date) }
    await api.post('/sales', payload)
    message.success('提交成功')
    resetForm()
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}

function formatDate(ts) {
  if (!ts) return new Date().toISOString().split('T')[0]
  const d = new Date(ts)
  return d.toISOString().split('T')[0]
}

function resetForm() {
  Object.assign(form, {
    product_92_volume: 0,
    product_92_amount: 0,
    product_95_volume: 0,
    product_95_amount: 0,
    product_98_volume: 0,
    product_98_amount: 0,
    diesel_volume: 0,
    diesel_amount: 0,
    notes: '',
    report_date: getTodayTimestamp(),
  })
}
</script>
