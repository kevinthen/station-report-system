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
  { path: '/login', name: 'login', component: Login, meta: { public: true } },
  {
    path: '/',
    component: AppLayout,
    meta: { requiresAuth: true },
    children: [
      { path: '', name: 'dashboard', component: Dashboard },
      { path: 'sales', name: 'sales', component: SalesReport, meta: { managerOnly: true } },
      { path: 'sales/history', name: 'sales-history', component: SalesHistory },
      { path: 'inventory', name: 'inventory', component: InventoryReport, meta: { managerOnly: true } },
      { path: 'inventory/history', name: 'inventory-history', component: InventoryHistory },
      { path: 'prices', name: 'prices', component: PricesReport, meta: { managerOnly: true } },
      { path: 'prices/history', name: 'prices-history', component: PricesHistory },
      { path: 'attendance', name: 'attendance', component: AttendanceReport, meta: { managerOnly: true } },
      { path: 'attendance/history', name: 'attendance-history', component: AttendanceHistory },
      { path: 'repairs', name: 'repairs', component: RepairsReport, meta: { managerOnly: true } },
      { path: 'repairs/history', name: 'repairs-history', component: RepairsHistory },
      { path: 'other-ops', name: 'other-ops', component: OtherOpsReport, meta: { managerOnly: true } },
      { path: 'other-ops/history', name: 'other-ops-history', component: OtherOpsHistory },
      { path: 'admin/stations', name: 'admin-stations', component: AdminStations, meta: { adminOnly: true } },
      { path: 'admin/users', name: 'admin-users', component: AdminUsers, meta: { adminOnly: true } },
      { path: 'admin/overview', name: 'admin-overview', component: AdminOverview, meta: { adminOnly: true } },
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
  } else if (!auth.isLoggedIn) {
    next('/login')
  } else if (to.meta.adminOnly && !auth.isAdmin) {
    next('/')
  } else if (to.meta.managerOnly && !auth.isManager && !auth.isAdmin) {
    next('/')
  } else {
    next()
  }
})

export default router
