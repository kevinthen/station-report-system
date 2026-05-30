<template>
  <div>
    <n-h2>价格信息填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-form-item label="生效日期" path="effective_date">
          <n-date-picker v-model:value="form.effective_date" type="date" clearable />
        </n-form-item>
        <n-grid :cols="2" :x-gap="12">
          <n-grid-item><n-form-item label="92# 挂牌价"><n-input-number v-model:value="form.product_92_price" :min="0" :step="0.01" style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="92# 促销价"><n-input-number v-model:value="form.product_92_promo" :min="0" :step="0.01" placeholder="无" clearable style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="95# 挂牌价"><n-input-number v-model:value="form.product_95_price" :min="0" :step="0.01" style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="95# 促销价"><n-input-number v-model:value="form.product_95_promo" :min="0" :step="0.01" placeholder="无" clearable style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="98# 挂牌价"><n-input-number v-model:value="form.product_98_price" :min="0" :step="0.01" style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="98# 促销价"><n-input-number v-model:value="form.product_98_promo" :min="0" :step="0.01" placeholder="无" clearable style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="柴油挂牌价"><n-input-number v-model:value="form.diesel_price" :min="0" :step="0.01" style="width: 100%" /></n-form-item></n-grid-item>
          <n-grid-item><n-form-item label="柴油促销价"><n-input-number v-model:value="form.diesel_promo" :min="0" :step="0.01" placeholder="无" clearable style="width: 100%" /></n-form-item></n-grid-item>
        </n-grid>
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
const today = new Date(); today.setHours(0, 0, 0, 0)

const form = ref({
  effective_date: today.getTime(),
  product_92_price: 0,
  product_92_promo: null,
  product_95_price: 0,
  product_95_promo: null,
  product_98_price: 0,
  product_98_promo: null,
  diesel_price: 0,
  diesel_promo: null,
})

const rules = {
  effective_date: [{ required: true, message: '请选择日期' }],
}

async function handleSubmit() {
  loading.value = true
  try {
    const payload = { ...form.value, effective_date: format(new Date(form.value.effective_date), 'yyyy-MM-dd') }
    await api.post('/prices', payload)
    message.success('提交成功')
    form.value = {
      effective_date: today.getTime(),
      product_92_price: 0, product_92_promo: null,
      product_95_price: 0, product_95_promo: null,
      product_98_price: 0, product_98_promo: null,
      diesel_price: 0, diesel_promo: null,
    }
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}
</script>
