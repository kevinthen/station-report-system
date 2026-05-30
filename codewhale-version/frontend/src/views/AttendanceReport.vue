<template>
  <div>
    <n-h2>考勤排班 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" label-placement="left" label-width="100px">
        <n-grid :cols="3" :x-gap="16">
          <n-gi>
            <n-form-item label="日期"><n-date-picker v-model:value="form.record_date" type="date" /></n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="员工姓名">
              <n-input v-model:value="form.staff_name" placeholder="姓名" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="班次">
              <n-select v-model:value="form.shift" :options="shifts" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="出勤状态">
              <n-select v-model:value="form.status" :options="statuses" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="备注">
              <n-input v-model:value="form.notes" placeholder="备注" />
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

const shifts = [
  { label: '早班', value: '早班' },
  { label: '中班', value: '中班' },
  { label: '晚班', value: '晚班' },
]
const statuses = [
  { label: '出勤', value: '出勤' },
  { label: '请假', value: '请假' },
  { label: '休息', value: '休息' },
]

const form = reactive({
  station_id: authStore.user?.station_id || null,
  record_date: getTodayTimestamp(),
  staff_name: '',
  shift: null,
  status: null,
  notes: '',
})

onMounted(async () => {
  if (authStore.isAdmin) stations.value = await stationsOptions()
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, record_date: formatDate(form.record_date) }
    await api.post('/attendance', payload)
    message.success('提交成功')
    form.staff_name = ''
    form.shift = null
    form.status = null
    form.notes = ''
    form.record_date = getTodayTimestamp()
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>
