<template>
  <div>
    <n-h2>考勤排班填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-grid :cols="3" :x-gap="12">
          <n-grid-item>
            <n-form-item label="日期" path="record_date">
              <n-date-picker v-model:value="form.record_date" type="date" clearable />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="员工姓名" path="staff_name">
              <n-input v-model:value="form.staff_name" placeholder="姓名" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="班次" path="shift">
              <n-select v-model:value="form.shift" :options="[
                { label: '早班', value: '早班' },
                { label: '中班', value: '中班' },
                { label: '晚班', value: '晚班' },
              ]" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="状态" path="status">
              <n-select v-model:value="form.status" :options="[
                { label: '出勤', value: '出勤' },
                { label: '请假', value: '请假' },
                { label: '休息', value: '休息' },
              ]" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item span="2">
            <n-form-item label="备注" path="notes">
              <n-input v-model:value="form.notes" placeholder="备注" />
            </n-form-item>
          </n-grid-item>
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
  record_date: today.getTime(),
  staff_name: '',
  shift: null,
  status: null,
  notes: '',
})

const rules = {
  record_date: [{ required: true, message: '请选择日期' }],
  staff_name: [{ required: true, message: '请输入员工姓名' }],
  shift: [{ required: true, message: '请选择班次' }],
  status: [{ required: true, message: '请选择状态' }],
}

async function handleSubmit() {
  loading.value = true
  try {
    await api.post('/attendance', { ...form.value, record_date: format(new Date(form.value.record_date), 'yyyy-MM-dd') })
    message.success('提交成功')
    form.value = { record_date: today.getTime(), staff_name: '', shift: null, status: null, notes: '' }
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}
</script>
