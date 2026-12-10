import { reactive } from 'vue'
import { apiFetch, getToken, setToken } from '@/api/client'
import type { UserProfile } from '@/types/site'

const state = reactive<{
  user: UserProfile | null
  loading: boolean
  initialized: boolean
}>({
  user: null,
  loading: false,
  initialized: false,
})

export function useAuthStore() {
  async function fetchMe() {
    if (!getToken()) {
      state.user = null
      state.initialized = true
      return null
    }
    state.loading = true
    try {
      const data = await apiFetch<{ user: UserProfile }>('/auth/me')
      state.user = data.user
      return data.user
    } catch {
      setToken(null)
      state.user = null
      return null
    } finally {
      state.loading = false
      state.initialized = true
    }
  }

  async function login(email: string, password: string) {
    const data = await apiFetch<{ access_token: string; user: UserProfile }>('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    })
    setToken(data.access_token)
    state.user = data.user
    state.initialized = true
    return data.user
  }

  async function register(email: string, name: string, password: string) {
    const data = await apiFetch<{ access_token: string; user: UserProfile }>('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, name, password }),
    })
    setToken(data.access_token)
    state.user = data.user
    state.initialized = true
    return data.user
  }

  function logout() {
    setToken(null)
    state.user = null
  }

  function setUser(user: UserProfile) {
    state.user = user
  }

  return {
    state,
    fetchMe,
    login,
    register,
    logout,
    setUser,
  }
}
