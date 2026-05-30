<template>
  <div>
    <n-h2>库存管理 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" label-placement="left" label-width="120px">
        <n-grid :cols="2" :x-gap="16">
          <n-gi>
            <n-form-item label="日期">
              <n-date-picker v-model:value="form.record_date" type="date" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油罐编号">
              <n-input v-model:value="form.tank_no" placeholder="如 T-01" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油品类型">
              <n-select v-model:value="form.product_type" :options="productTypes" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="液位高度(cm)">
              <n-input-number v-model:value="form.tank_level" :min="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="库存量(升)">
              <n-input-number v-model:value="form.stock_volume" :min="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油温(℃)">
              <n-input-number v-model:value="form.temperature" />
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
import { getTodayTimestamp, formatDate, stationsOptions } from '@/utils'

const authStore = useAuthStore()
const message = useMessage()
const submitting = ref(false)
const stations = ref([])

const productTypes = [
  { label: '92# 汽油', value: '92#汽油' },
  { label: '95# 汽油', value: '95#汽油' },
  { label: '98# 汽油', value: '98#汽油' },
  { label: '柴油', value: '柴油' },
]

const form = reactive({
  station_id: authStore.user?.station_id || null,
  record_date: getTodayTimestamp(),
  tank_no: '',
  product_type: null,
  tank_level: 0,
  stock_volume: 0,
  temperature: null,
  notes: '',
})

onMounted(async () => {
  if (authStore.isAdmin) stations.value = await stationsOptions()
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, record_date: formatDate(form.record_date) }
    await api.post('/inventory', payload)
    message.success('提交成功')
    Object.assign(form, {
      tank_no: '', product_type: null, tank_level: 0, stock_volume: 0, temperature: null, notes: '',
      record_date: getTodayTimestamp(),
    })
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>
