<template>
  <div>
    <n-h2>设备报修</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-grid :cols="2" :x-gap="12">
          <n-grid-item>
            <n-form-item label="报修日期" path="report_date">
              <n-date-picker v-model:value="form.report_date" type="date" clearable />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="设备名称" path="equipment">
              <n-input v-model:value="form.equipment" placeholder="设备名称/编号" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="紧急程度" path="severity">
              <n-select v-model:value="form.severity" :options="[
                { label: '紧急', value: '紧急' },
                { label: '普通', value: '普通' },
                { label: '低', value: '低' },
              ]" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="状态" path="status">
              <n-select v-model:value="form.status" :options="[
                { label: '待处理', value: '待处理' },
                { label: '处理中', value: '处理中' },
                { label: '已完成', value: '已完成' },
              ]" />
            </n-form-item>
          </n-grid-item>
        </n-grid>
        <n-form-item label="故障描述" path="issue_description">
          <n-input v-model:value="form.issue_description" type="textarea" rows="3" placeholder="请详细描述故障情况" />
        </n-form-item>
        <n-form-item label="处理结果" path="resolution">
          <n-input v-model:value="form.resolution" type="textarea" rows="2" placeholder="处理结果（可选）" />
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
const today = new Date(); today.setHours(0, 0, 0, 0)

const form = ref({
  report_date: today.getTime(),
  equipment: '',
  issue_description: '',
  severity: '普通',
  status: '待处理',
  resolution: '',
})

const rules = {
  report_date: [{ required: true, message: '请选择日期' }],
  equipment: [{ required: true, message: '请输入设备名称' }],
  issue_description: [{ required: true, message: '请输入故障描述' }],
}

async function handleSubmit() {
  loading.value = true
  try {
    await api.post('/repairs', { ...form.value, report_date: format(new Date(form.value.report_date), 'yyyy-MM-dd') })
    message.success('提交成功')
    form.value = { report_date: today.getTime(), equipment: '', issue_description: '', severity: '普通', status: '待处理', resolution: '' }
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}
</script>
