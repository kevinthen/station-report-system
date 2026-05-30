import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import Login from '@/views/Login.vue'
import AppLayout from '@/components/AppLayout.vue'
import Dashboard from '@/views/Dashboard.vue'
import SalesReport from '@/views/SalesReport.vue'
import SalesHistory from '@/views/SalesHistory.vue'
import InventoryReport from '@/views/InventoryReport.vue'
import InventoryHistory from '@/views/InventoryHistory.vue'
import PricesReport from '@/views/PricesReport.vue'
import PricesHistory from '@/views/PricesHistory.vue'
import AttendanceReport from '@/views/AttendanceReport.vue'
import AttendanceHistory from '@/views/AttendanceHistory.vue'
import RepairsReport from '@/views/RepairsReport.vue'
import RepairsHistory from '@/views/RepairsHistory.vue'
import OtherOpsReport from '@/views/OtherOpsReport.vue'
import OtherOpsHistory from '@/views/OtherOpsHistory.vue'
import AdminStations from '@/views/AdminStations.vue'
import AdminUsers from '@/views/AdminUsers.vue'
import AdminOverview from '@/views/AdminOverview.vue'

const routes = [
  { path: '/login', name: 'Login', component: Login, meta: { public: true } },
  {
    path: '/',
    component: AppLayout,
    meta: { requiresAuth: true },
    children: [
      { path: '', name: 'Dashboard', component: Dashboard },
      { path: 'sales', name: 'SalesReport', component: SalesReport, meta: { role: 'manager' } },
      { path: 'sales/history', name: 'SalesHistory', component: SalesHistory },
      { path: 'inventory', name: 'InventoryReport', component: InventoryReport, meta: { role: 'manager' } },
      { path: 'inventory/history', name: 'InventoryHistory', component: InventoryHistory },
      { path: 'prices', name: 'PricesReport', component: PricesReport, meta: { role: 'manager' } },
      { path: 'prices/history', name: 'PricesHistory', component: PricesHistory },
      { path: 'attendance', name: 'AttendanceReport', component: AttendanceReport, meta: { role: 'manager' } },
      { path: 'attendance/history', name: 'AttendanceHistory', component: AttendanceHistory },
      { path: 'repairs', name: 'RepairsReport', component: RepairsReport, meta: { role: 'manager' } },
      { path: 'repairs/history', name: 'RepairsHistory', component: RepairsHistory },
      { path: 'other-ops', name: 'OtherOpsReport', component: OtherOpsReport, meta: { role: 'manager' } },
      { path: 'other-ops/history', name: 'OtherOpsHistory', component: OtherOpsHistory },
      { path: 'admin/stations', name: 'AdminStations', component: AdminStations, meta: { role: 'admin' } },
      { path: 'admin/users', name: 'AdminUsers', component: AdminUsers, meta: { role: 'admin' } },
      { path: 'admin/overview', name: 'AdminOverview', component: AdminOverview, meta: { role: 'admin' } },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (to.meta.public) {
    next()
    return
  }
  if (!auth.isLoggedIn) {
    next('/login')
    return
  }
  if (to.meta.role && auth.user?.role !== to.meta.role) {
    next('/')
    return
  }
  next()
})

export default router
