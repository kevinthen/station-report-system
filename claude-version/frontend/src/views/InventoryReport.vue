<template>
  <div>
    <n-h2>库存填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-form-item label="日期" path="record_date">
          <n-date-picker v-model:value="form.record_date" type="date" clearable />
        </n-form-item>
        <n-grid :cols="2" :x-gap="12">
          <n-grid-item>
            <n-form-item label="油罐编号" path="tank_no">
              <n-input v-model:value="form.tank_no" placeholder="如 T-01" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="油品类型" path="product_type">
              <n-select v-model:value="form.product_type" :options="productOptions" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="液位高度(cm)" path="tank_level">
              <n-input-number v-model:value="form.tank_level" :min="0" :step="0.1" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="库存量(升)" path="stock_volume">
              <n-input-number v-model:value="form.stock_volume" :min="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="油温(℃)" path="temperature">
              <n-input-number v-model:value="form.temperature" :step="0.1" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
        </n-grid>
        <n-form-item label="备注" path="notes">
          <n-input v-model:value="form.notes" type="textarea" placeholder="备注信息" />
        </n-form-item>
        <n-form-item>
          <n-button type="primary" :loading="loading" @click="handleSubmit">提交</n-button>
        </n-form-item>
      </n-form>
    </n-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useMessage } from 'naive-ui'
import { format } from 'date-fns'
import api from '@/api'

const message = useMessage()
const loading = ref(false)
const formRef = ref(null)
const today = new Date()
today.setHours(0, 0, 0, 0)

const productOptions = [
  { label: '92# 汽油', value: '92#' },
  { label: '95# 汽油', value: '95#' },
  { label: '98# 汽油', value: '98#' },
  { label: '柴油', value: '柴油' },
]

const form = ref({
  record_date: today.getTime(),
  tank_no: '',
  product_type: null,
  tank_level: 0,
  stock_volume: 0,
  temperature: 0,
  notes: '',
})

const rules = {
  record_date: [{ required: true, message: '请选择日期' }],
  tank_no: [{ required: true, message: '请输入油罐编号' }],
  product_type: [{ required: true, message: '请选择油品类型' }],
}

async function handleSubmit() {
  loading.value = true
  try {
    const payload = { ...form.value, record_date: format(new Date(form.value.record_date), 'yyyy-MM-dd') }
    await api.post('/inventory', payload)
    message.success('提交成功')
    form.value = {
      record_date: today.getTime(),
      tank_no: '',
      product_type: null,
      tank_level: 0,
      stock_volume: 0,
      temperature: 0,
      notes: '',
    }
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}
</script>
