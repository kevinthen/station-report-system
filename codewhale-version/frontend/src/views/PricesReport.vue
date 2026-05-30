<template>
  <div>
    <n-h2>价格信息 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" label-placement="left" label-width="140px">
        <n-grid :cols="2" :x-gap="16">
          <n-gi>
            <n-form-item label="生效日期">
              <n-date-picker v-model:value="form.effective_date" type="date" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" />
            </n-form-item>
          </n-gi>
          <n-gi><n-form-item label="92# 挂牌价"><n-input-number v-model:value="form.product_92_price" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="92# 促销价"><n-input-number v-model:value="form.product_92_promo" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="95# 挂牌价"><n-input-number v-model:value="form.product_95_price" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="95# 促销价"><n-input-number v-model:value="form.product_95_promo" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="98# 挂牌价"><n-input-number v-model:value="form.product_98_price" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="98# 促销价"><n-input-number v-model:value="form.product_98_promo" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="柴油挂牌价"><n-input-number v-model:value="form.diesel_price" :min="0" /></n-form-item></n-gi>
          <n-gi><n-form-item label="柴油促销价"><n-input-number v-model:value="form.diesel_promo" :min="0" /></n-form-item></n-gi>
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

const form = reactive({
  station_id: authStore.user?.station_id || null,
  effective_date: getTodayTimestamp(),
  product_92_price: 0, product_92_promo: null,
  product_95_price: 0, product_95_promo: null,
  product_98_price: 0, product_98_promo: null,
  diesel_price: 0, diesel_promo: null,
})

onMounted(async () => {
  if (authStore.isAdmin) stations.value = await stationsOptions()
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, effective_date: formatDate(form.effective_date) }
    await api.post('/prices', payload)
    message.success('提交成功')
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>
