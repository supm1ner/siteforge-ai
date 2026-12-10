<script setup lang="ts">
import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowRight } from 'lucide-vue-next'
import { useAuthStore } from '@/stores/auth'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import ParticlesCanvas from '@/components/effects/ParticlesCanvas.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const mode = ref<'login' | 'register'>(route.query.mode === 'register' ? 'register' : 'login')
const modeOptions = [
  { value: 'login', label: 'Вход' },
  { value: 'register', label: 'Регистрация' },
]

const email = ref('')
const name = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

watch(
  () => route.query.mode,
  (val) => {
    mode.value = val === 'register' ? 'register' : 'login'
  },
)

async function submit() {
  error.value = ''
  loading.value = true
  try {
    if (mode.value === 'register') {
      await auth.register(email.value, name.value || 'Пользователь', password.value)
    } else {
      await auth.login(email.value, password.value)
    }
    const redirect = (route.query.redirect as string) || '/dashboard'
    router.push(redirect)
  } catch (err: any) {
    error.value = err.message || 'Ошибка авторизации'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="relative flex min-h-[calc(100vh-56px)] items-center justify-center overflow-hidden bg-[#060608] px-4 py-14">
    <div class="pointer-events-none absolute inset-0 [mask-image:radial-gradient(ellipse_at_center,black_25%,transparent_78%)]">
      <div class="absolute inset-0 bg-hairline-grid" />
      <AuroraBackground primary-color="#6366f1" secondary-color="#06b6d4" />
      <ParticlesCanvas color="#a5b4fc" :count="30" />
    </div>

    <SpotlightCard class="relative z-10 w-full max-w-md rounded-2xl border border-white/[0.1] bg-[#0c0d12]/90 p-8 shadow-[0_30px_100px_rgba(0,0,0,0.85)] backdrop-blur-xl">
      <div class="mb-6 flex items-center justify-between gap-3">
        <div>
          <h1 class="text-xl font-semibold tracking-tight text-white">
            {{ mode === 'register' ? 'Создать аккаунт' : 'Добро пожаловать' }}
          </h1>
          <p class="mt-1 text-xs text-zinc-400">
            {{ mode === 'register' ? '2 сайта и 5 ИИ-генераций бесплатно' : 'Войдите для доступа к проектам' }}
          </p>
        </div>
        <RubberSegment v-model="mode" :options="modeOptions" accent-color="#6366f1" size="sm" />
      </div>

      <div v-if="error" class="mb-4 rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-2.5 text-sm text-rose-300">
        {{ error }}
      </div>

      <form @submit.prevent="submit" class="space-y-4">
        <div v-if="mode === 'register'">
          <label class="font-mono-accent mb-1.5 block text-[11px] uppercase tracking-wider text-zinc-400">Имя</label>
          <input
            v-model="name"
            type="text"
            required
            placeholder="Алексей"
            class="w-full rounded-xl border border-white/10 bg-black/50 px-4 py-2.5 text-sm text-white placeholder-zinc-600 outline-none transition focus:border-indigo-500"
          />
        </div>
        <div>
          <label class="font-mono-accent mb-1.5 block text-[11px] uppercase tracking-wider text-zinc-400">Email</label>
          <input
            v-model="email"
            type="email"
            required
            placeholder="you@example.ru"
            class="w-full rounded-xl border border-white/10 bg-black/50 px-4 py-2.5 text-sm text-white placeholder-zinc-600 outline-none transition focus:border-indigo-500"
          />
        </div>
        <div>
          <label class="font-mono-accent mb-1.5 block text-[11px] uppercase tracking-wider text-zinc-400">Пароль</label>
          <input
            v-model="password"
            type="password"
            required
            minlength="6"
            placeholder="Минимум 6 символов"
            class="w-full rounded-xl border border-white/10 bg-black/50 px-4 py-2.5 text-sm text-white placeholder-zinc-600 outline-none transition focus:border-indigo-500"
          />
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="mt-2 inline-flex w-full items-center justify-center gap-2 rounded-full bg-white py-3 text-sm font-semibold text-zinc-950 shadow-[0_0_30px_rgba(255,255,255,0.14)] transition hover:bg-zinc-200 disabled:opacity-50"
        >
          <span>{{ loading ? 'Подождите...' : mode === 'register' ? 'Зарегистрироваться' : 'Войти' }}</span>
          <ArrowRight class="h-4 w-4" />
        </button>
      </form>
    </SpotlightCard>
  </div>
</template>
