<template>
  <div>
    <n-h2>设备报修 - 填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" label-placement="left" label-width="100px">
        <n-grid :cols="2" :x-gap="16">
          <n-gi>
            <n-form-item label="报修日期"><n-date-picker v-model:value="form.report_date" type="date" /></n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="油站" v-if="authStore.isAdmin">
              <n-select v-model:value="form.station_id" :options="stations" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="设备名称">
              <n-input v-model:value="form.equipment" placeholder="设备名称/编号" />
            </n-form-item>
          </n-gi>
          <n-gi>
            <n-form-item label="紧急程度">
              <n-select v-model:value="form.severity" :options="severities" />
            </n-form-item>
          </n-gi>
          <n-gi span="2">
            <n-form-item label="故障描述">
              <n-input v-model:value="form.issue_description" type="textarea" rows="3" />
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

const severities = [
  { label: '紧急', value: '紧急' },
  { label: '普通', value: '普通' },
  { label: '低', value: '低' },
]

const form = reactive({
  station_id: authStore.user?.station_id || null,
  report_date: getTodayTimestamp(),
  equipment: '',
  issue_description: '',
  severity: '普通',
  status: '待处理',
  resolution: '',
})

onMounted(async () => {
  if (authStore.isAdmin) stations.value = await stationsOptions()
})

async function handleSubmit() {
  submitting.value = true
  try {
    const payload = { ...form, report_date: formatDate(form.report_date) }
    await api.post('/repairs', payload)
    message.success('提交成功')
    form.equipment = ''
    form.issue_description = ''
    form.severity = '普通'
    form.report_date = getTodayTimestamp()
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    submitting.value = false
  }
}
</script>
