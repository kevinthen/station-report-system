<template>
  <div>
    <n-h2>用户管理</n-h2>
    <n-space style="margin-bottom: 16px">
      <n-button type="primary" @click="showModal = true">新增用户</n-button>
    </n-space>
    <n-data-table :columns="columns" :data="data" :loading="loading" :bordered="true" :row-key="(r) => r.id" />

    <n-modal v-model:show="showModal" title="新增用户" preset="card" style="width: 450px">
      <n-form :model="newUser">
        <n-form-item label="用户名">
          <n-input v-model:value="newUser.username" placeholder="登录用户名" />
        </n-form-item>
        <n-form-item label="密码">
          <n-input v-model:value="newUser.password" type="password" placeholder="密码" />
        </n-form-item>
        <n-form-item label="显示名称">
          <n-input v-model:value="newUser.display_name" placeholder="显示名称" />
        </n-form-item>
        <n-form-item label="角色">
          <n-select v-model:value="newUser.role" :options="roles" />
        </n-form-item>
        <n-form-item label="所属油站" v-if="newUser.role === 'manager'">
          <n-select v-model:value="newUser.station_id" :options="stationOptions" />
        </n-form-item>
      </n-form>
      <template #footer>
        <n-button @click="showModal = false">取消</n-button>
        <n-button type="primary" :loading="creating" @click="createUser" style="margin-left: 8px">确定</n-button>
      </template>
    </n-modal>
  </div>
</template>

<script setup>
import { ref, computed, h, onMounted } from 'vue'
import { useMessage, useDialog, NButton } from 'naive-ui'
import api from '@/api'

const message = useMessage()
const dialog = useDialog()
const loading = ref(false)
const creating = ref(false)
const data = ref([])
const stations = ref([])
const showModal = ref(false)

const roles = [
  { label: '管理员', value: 'admin' },
  { label: '油站站长', value: 'manager' },
]

const newUser = ref({
  username: '',
  password: '',
  display_name: '',
  role: 'manager',
  station_id: null,
})

const stationOptions = computed(() =>
  stations.value.map(s => ({ label: `${s.name} - ${s.full_name || ''}`, value: s.id }))
)

const columns = [
  { title: 'ID', key: 'id', width: 60 },
  { title: '用户名', key: 'username', width: 100 },
  { title: '显示名称', key: 'display_name', width: 100 },
  {
    title: '角色', key: 'role', width: 80,
    render(row) {
      return row.role === 'admin' ? '管理员' : '油站站长'
    }
  },
  { title: '所属油站', key: 'station_id', width: 100 },
  { title: '创建时间', key: 'created_at', width: 160 },
  {
    title: '操作', width: 80,
    render(row) {
      if (row.role === 'admin') return ''
      return h(NButton, {
        type: 'error', size: 'small', quaternary: true,
        onClick: () => deleteUser(row),
      }, { default: () => '删除' })
    }
  },
]

async function loadData() {
  loading.value = true
  try {
    const [usersRes, stationsRes] = await Promise.all([
      api.get('/users'),
      api.get('/stations'),
    ])
    data.value = usersRes.data
    stations.value = stationsRes.data
  } catch (e) {
    message.error('加载失败: ' + (e.response?.data?.detail || e.message))
  }
  loading.value = false
}

async function createUser() {
  creating.value = true
  try {
    await api.post('/users', newUser.value)
    message.success('创建成功')
    showModal.value = false
    newUser.value = { username: '', password: '', display_name: '', role: 'manager', station_id: null }
    await loadData()
  } catch (e) {
    message.error(e.response?.data?.detail || '创建失败')
  } finally {
    creating.value = false
  }
}

function deleteUser(row) {
  dialog.warning({
    title: '确认删除',
    content: `确定要删除用户 ${row.display_name || row.username} 吗？`,
    positiveText: '确定',
    negativeText: '取消',
    onPositiveClick: async () => {
      try {
        await api.delete(`/users/${row.id}`)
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
