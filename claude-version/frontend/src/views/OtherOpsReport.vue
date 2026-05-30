<template>
  <div>
    <n-h2>其他运营数据填报</n-h2>
    <n-card>
      <n-form ref="formRef" :model="form" :rules="rules">
        <n-grid :cols="3" :x-gap="12">
          <n-grid-item>
            <n-form-item label="日期" path="record_date">
              <n-date-picker v-model:value="form.record_date" type="date" clearable />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="类别" path="category">
              <n-select v-model:value="form.category" :options="[
                { label: '便利店', value: '便利店' },
                { label: '洗车', value: '洗车' },
                { label: '其他', value: '其他' },
              ]" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="项目名称" path="item_name">
              <n-input v-model:value="form.item_name" placeholder="项目名称" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="金额(元)" path="amount">
              <n-input-number v-model:value="form.amount" :min="0" style="width: 100%" />
            </n-form-item>
          </n-grid-item>
          <n-grid-item>
            <n-form-item label="数量" path="quantity">
              <n-input-number v-model:value="form.quantity" :min="0" style="width: 100%" />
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
const today = new Date(); today.setHours(0, 0, 0, 0)

const form = ref({
  record_date: today.getTime(),
  category: null,
  item_name: '',
  amount: 0,
  quantity: 0,
  notes: '',
})

const rules = {
  record_date: [{ required: true, message: '请选择日期' }],
  category: [{ required: true, message: '请选择类别' }],
  item_name: [{ required: true, message: '请输入项目名称' }],
}

async function handleSubmit() {
  loading.value = true
  try {
    await api.post('/other-ops', { ...form.value, record_date: format(new Date(form.value.record_date), 'yyyy-MM-dd') })
    message.success('提交成功')
    form.value = { record_date: today.getTime(), category: null, item_name: '', amount: 0, quantity: 0, notes: '' }
  } catch (e) {
    message.error(e.response?.data?.detail || '提交失败')
  } finally {
    loading.value = false
  }
}
</script>
