<template>
  <div>
    <n-h2>油站管理</n-h2>
    <n-space style="margin-bottom: 16px">
      <n-button type="primary" @click="showModal = true">新增油站</n-button>
    </n-space>
    <n-data-table :columns="columns" :data="data" :loading="loading" :bordered="true" :row-key="(r) => r.id" />
    
    <n-modal v-model:show="showModal" title="新增油站" preset="card" style="width: 400px">
      <n-form :model="newStation">
        <n-form-item label="油站缩写">
          <n-input v-model:value="newStation.name" placeholder="如 QK" />
        </n-form-item>
        <n-form-item label="油站全称">
          <n-input v-model:value="newStation.full_name" placeholder="如 QK加油站" />
        </n-form-item>
      </n-form>
      <template #footer>
        <n-button @click="showModal = false">取消</n-button>
        <n-button type="primary" :loading="creating" @click="createStation" style="margin-left: 8px">确定</n-button>
      </template>
    </n-modal>
  </div>
</template>

<script setup>
import { ref, h, onMounted } from 'vue'
import { useMessage, useDialog, NButton } from 'naive-ui'
import api from '@/api'

const message = useMessage()
const dialog = useDialog()
const loading = ref(false)
const creating = ref(false)
const data = ref([])
const showModal = ref(false)
const newStation = ref({ name: '', full_name: '' })

const columns = [
  { title: 'ID', key: 'id', width: 60 },
  { title: '缩写', key: 'name', width: 100 },
  { title: '全称', key: 'full_name' },
  { title: '创建时间', key: 'created_at', width: 160 },
  {
    title: '操作', width: 80,
    render(row) {
      return h(NButton, {
        type: 'error', size: 'small', quaternary: true,
        onClick: () => deleteStation(row),
      }, { default: () => '删除' })
    }
  },
]

async function loadData() {
  loading.value = true
  try {
    const res = await api.get('/stations')
    data.value = res.data
  } catch (e) {
    message.error('加载失败: ' + (e.response?.data?.detail || e.message))
  }
  loading.value = false
}

async function createStation() {
  creating.value = true
  try {
    await api.post('/stations', newStation.value)
    message.success('创建成功')
    showModal.value = false
    newStation.value = { name: '', full_name: '' }
    await loadData()
  } catch (e) {
    message.error(e.response?.data?.detail || '创建失败')
  } finally {
    creating.value = false
  }
}

function deleteStation(row) {
  dialog.warning({
    title: '确认删除',
    content: `确定要删除油站 ${row.name} 吗？`,
    positiveText: '确定',
    negativeText: '取消',
    onPositiveClick: async () => {
      try {
        await api.delete(`/stations/${row.id}`)
        message.success('删除成功')
        await loadData()
      } catch (e) {
        message.error(e.response?.data?.detail || '删除失败')
      }
    }
  })
}

onMounted(loadData)
</script>
