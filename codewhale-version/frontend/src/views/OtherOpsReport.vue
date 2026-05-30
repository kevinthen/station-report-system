<template>
  <div>
    <n-h2>其他运营数据 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" label-placement="left" label-width="100px">
        <n-grid :cols="2" :x-gap="16">
          <n-gi>
            <n-form-item label="日期"><n-date-picker v-model:value="form.record_date" type="date" /></n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="类别">
              <n-select v-model:value="form.category" :options="categories" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="项目名称">
              <n-input v-model:value="form.item_name" placeholder="项目名称" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="金额(元)">
              <n-input-number v-model:value="form.amount" :min="0" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="数量">
              <n-input-number v-model:value="form.quantity" :min="0" />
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

const categories = [
  { label: '便利店', value: '便利店' },
  { label: '洗车', value: '洗车' },
  { label: '其他', value: '其他' },
]

const form = reactive({
  station_id: authStore.user?.station_id || null,
  record_date: getTodayTimestamp(),
  category: null,
  item_name: '',
  amount: 0,
  quantity: 0,
  notes: '',
})

onMounted(async () => {
  if (authStore.isAdmin) stations.value = await stationsOptions()
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, record_date: formatDate(form.record_date) }
    await api.post('/other-ops', payload)
    message.success('提交成功')
    form.category = null
    form.item_name = ''
    form.amount = 0
    form.quantity = 0
    form.notes = ''
    form.record_date = getTodayTimestamp()
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>
