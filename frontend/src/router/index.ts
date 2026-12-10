import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'landing', component: () => import('@/views/LandingView.vue') },
    { path: '/auth', name: 'auth', component: () => import('@/views/AuthView.vue') },
    { path: '/dashboard', name: 'dashboard', component: () => import('@/views/DashboardView.vue'), meta: { requiresAuth: true } },
    { path: '/templates', name: 'templates', component: () => import('@/views/TemplatesView.vue') },
    { path: '/editor/:id', name: 'editor', component: () => import('@/views/EditorView.vue'), meta: { requiresAuth: true } },
    { path: '/billing', name: 'billing', component: () => import('@/views/BillingView.vue'), meta: { requiresAuth: true } },
    { path: '/s/:slug', name: 'public-site', component: () => import('@/views/PublishedSiteView.vue') },
  ],
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()
  if (!auth.state.initialized) {
    await auth.fetchMe()
  }
  if (to.meta.requiresAuth && !auth.state.user) {
    return { name: 'auth', query: { redirect: to.fullPath } }
  }
  return true
})

export default router
