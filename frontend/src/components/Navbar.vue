<script setup lang="ts">
import { useRouter } from 'vue-router'
import { ArrowUpRight, LogOut } from 'lucide-vue-next'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()

function handleLogout() {
  auth.logout()
  router.push('/')
}
</script>

<template>
  <header class="fixed inset-x-0 top-0 z-40 border-b border-white/[0.06] bg-[#060608]/55 backdrop-blur-xl">
    <div class="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6">
      <router-link to="/" class="flex items-center gap-3 text-base font-semibold tracking-tight text-white">
        <span class="font-mono-accent flex h-7 w-7 items-center justify-center rounded-lg border border-white/15 bg-white/[0.06] text-xs font-bold text-white">
          SF
        </span>
        <span>SiteForge <span class="font-mono-accent text-xs font-normal text-indigo-300">AI</span></span>
      </router-link>

      <nav class="hidden items-center gap-8 text-sm text-zinc-400 md:flex">
        <a href="/#demos" class="transition hover:text-white">
          Примеры
        </a>
        <a href="/#features" class="transition hover:text-white">
          Возможности
        </a>
        <router-link to="/templates" class="transition hover:text-white">
          Шаблоны
        </router-link>
        <a href="/#pricing" class="transition hover:text-white">
          Тарифы
        </a>
        <router-link v-if="auth.state.user" to="/dashboard" class="transition hover:text-white">
          Проекты
        </router-link>
        <router-link v-if="auth.state.user" to="/billing" class="transition hover:text-white">
          Оплата
        </router-link>
      </nav>

      <div class="flex items-center gap-3">
        <template v-if="auth.state.user">
          <router-link
            to="/billing"
            class="font-mono-accent hidden rounded-full border border-white/10 bg-white/[0.04] px-3 py-1 text-xs text-zinc-300 transition hover:border-white/20 sm:inline-flex"
          >
            {{ auth.state.user.plan_name }}
          </router-link>
          <button
            @click="handleLogout"
            class="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.03] px-3.5 py-1.5 text-xs font-medium text-zinc-300 transition hover:border-white/20 hover:text-white"
          >
            <LogOut class="h-3.5 w-3.5" />
            <span class="hidden sm:inline">Выйти</span>
          </button>
        </template>
        <template v-else>
          <router-link
            to="/auth"
            class="px-3 py-1.5 text-sm text-zinc-400 transition hover:text-white"
          >
            Войти
          </router-link>
          <router-link
            to="/auth?mode=register"
            class="inline-flex items-center gap-1 rounded-full bg-white px-4 py-2 text-xs font-semibold text-zinc-950 transition hover:bg-zinc-200"
          >
            Начать бесплатно
            <ArrowUpRight class="h-3.5 w-3.5" />
          </router-link>
        </template>
      </div>
    </div>
  </header>
</template>
