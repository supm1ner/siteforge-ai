<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import {
  Wand2,
  Plus,
  ExternalLink,
  Pencil,
  Trash2,
  Globe,
  LayoutTemplate,
  ArrowUpRight,
} from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import { useAuthStore } from '@/stores/auth'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import SpecularButton from '@/components/effects/SpecularButton.vue'
import AiAssistantWizard, { type WizardPayload } from '@/components/AiAssistantWizard.vue'
import type { SiteItem } from '@/types/site'

const auth = useAuthStore()
const router = useRouter()

const sites = ref<SiteItem[]>([])
const loading = ref(true)
const error = ref('')

const generatorMode = ref<'wizard' | 'quick'>('wizard')
const generatorModeOptions = [
  { value: 'wizard', label: 'Помощник ИИ' },
  { value: 'quick', label: 'Быстрый промпт' },
]

const aiPrompt = ref('')
const aiStyle = ref<'dark' | 'light'>('dark')
const styleOptions = [
  { value: 'dark', label: 'Тёмная' },
  { value: 'light', label: 'Светлая' },
]
const quickModel = ref('gc/gemini-2.5-flash')
const quickModelOptions = [
  { value: 'gc/gemini-2.5-flash', label: 'Flash ~10с' },
  { value: 'am/nemotron-3-ultra-550b-a55b', label: 'Nemotron 550B' },
]
const generating = ref(false)

async function loadData() {
  loading.value = true
  try {
    const [sitesRes] = await Promise.all([apiFetch<{ sites: SiteItem[] }>('/sites'), auth.fetchMe()])
    sites.value = sitesRes.sites
  } catch (err: any) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}

onMounted(loadData)

async function generateFromWizard(payload: WizardPayload) {
  error.value = ''
  generating.value = true
  try {
    const aiRes = await apiFetch<{ generated: { title: string; theme: any; blocks: any[] } }>('/ai/generate-site', {
      method: 'POST',
      body: JSON.stringify(payload),
    })
    const created = await apiFetch<{ site: SiteItem }>('/sites', {
      method: 'POST',
      body: JSON.stringify({
        title: payload.brand_name || aiRes.generated.title || 'Новый сайт',
        theme: aiRes.generated.theme,
        blocks: aiRes.generated.blocks,
      }),
    })
    await auth.fetchMe()
    router.push(`/editor/${created.site.id}`)
  } catch (err: any) {
    error.value = err.message
  } finally {
    generating.value = false
  }
}

async function generateWithAi() {
  if (!aiPrompt.value.trim()) return
  error.value = ''
  generating.value = true
  try {
    const aiRes = await apiFetch<{ generated: { title: string; theme: any; blocks: any[] } }>('/ai/generate-site', {
      method: 'POST',
      body: JSON.stringify({ prompt: aiPrompt.value.trim(), style: aiStyle.value, model: quickModel.value }),
    })
    const created = await apiFetch<{ site: SiteItem }>('/sites', {
      method: 'POST',
      body: JSON.stringify({
        title: aiRes.generated.title || 'Новый сайт',
        theme: aiRes.generated.theme,
        blocks: aiRes.generated.blocks,
      }),
    })
    await auth.fetchMe()
    router.push(`/editor/${created.site.id}`)
  } catch (err: any) {
    error.value = err.message
  } finally {
    generating.value = false
  }
}

async function createBlankSite() {
  error.value = ''
  try {
    const created = await apiFetch<{ site: SiteItem }>('/sites', {
      method: 'POST',
      body: JSON.stringify({ title: 'Новый проект' }),
    })
    await auth.fetchMe()
    router.push(`/editor/${created.site.id}`)
  } catch (err: any) {
    error.value = err.message
  }
}

async function togglePublish(site: SiteItem) {
  error.value = ''
  try {
    const endpoint = site.is_published ? `/sites/${site.id}/unpublish` : `/sites/${site.id}/publish`
    const res = await apiFetch<{ site: SiteItem }>(endpoint, { method: 'POST' })
    const idx = sites.value.findIndex((s) => s.id === site.id)
    if (idx !== -1) sites.value[idx] = res.site
  } catch (err: any) {
    error.value = err.message
  }
}

async function deleteSite(site: SiteItem) {
  if (!confirm(`Удалить сайт «${site.title}»?`)) return
  try {
    await apiFetch(`/sites/${site.id}`, { method: 'DELETE' })
    sites.value = sites.value.filter((s) => s.id !== site.id)
    await auth.fetchMe()
  } catch (err: any) {
    error.value = err.message
  }
}
</script>

<template>
  <div class="relative min-h-[calc(100vh-56px)] overflow-hidden bg-[#060608]">
    <div class="pointer-events-none absolute inset-x-0 top-0 h-[520px] [mask-image:linear-gradient(to_bottom,black_30%,transparent_100%)]">
      <div class="absolute inset-0 bg-hairline-grid [mask-image:radial-gradient(ellipse_at_top,black_20%,transparent_75%)]" />
      <AuroraBackground primary-color="#6366f1" secondary-color="#06b6d4" />
    </div>

    <div class="relative z-10 mx-auto max-w-7xl px-4 pb-16 pt-24 sm:px-6">
      <div class="mb-8 flex flex-col justify-between gap-4 md:flex-row md:items-end">
        <div>
          <div class="font-mono-accent text-xs uppercase tracking-widest text-indigo-400">Рабочее пространство</div>
          <h1 class="mt-1 text-3xl font-semibold tracking-tight text-white">Мои проекты</h1>
        </div>
        <div class="flex flex-wrap items-center gap-2.5">
          <SpecularButton to="/templates" accent-color="#818cf8" variant="glass">
            <LayoutTemplate class="h-4 w-4 text-indigo-300" />
            <span>Из шаблона</span>
          </SpecularButton>
          <button
            @click="createBlankSite"
            class="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] px-5 py-3 text-sm font-medium text-zinc-200 transition hover:border-white/25 hover:text-white"
          >
            <Plus class="h-4 w-4" />
            Пустой сайт
          </button>
        </div>
      </div>

      <!-- Top Stats & Limits -->
      <div v-if="auth.state.user" class="mb-8 grid gap-4 md:grid-cols-3">
        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-6">
          <div class="font-mono-accent text-[11px] uppercase tracking-wider text-zinc-500">Текущий тариф</div>
          <div class="mt-2.5 flex items-center justify-between">
            <span class="text-xl font-semibold text-white">{{ auth.state.user.plan_name }}</span>
            <router-link
              to="/billing"
              class="inline-flex items-center gap-1 rounded-full border border-indigo-500/30 bg-indigo-500/15 px-3 py-1 text-xs font-semibold text-indigo-300 hover:bg-indigo-500/25"
            >
              Управлять <ArrowUpRight class="h-3.5 w-3.5" />
            </router-link>
          </div>
        </SpotlightCard>

        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-6">
          <div class="font-mono-accent text-[11px] uppercase tracking-wider text-zinc-500">Сайты</div>
          <div class="mt-2 flex items-baseline gap-2">
            <span class="font-mono-accent text-2xl font-bold text-white">{{ auth.state.user.sites_count }}</span>
            <span class="text-sm text-zinc-400">
              / {{ auth.state.user.max_sites === null ? 'Безлимит' : auth.state.user.max_sites }}
            </span>
          </div>
          <div v-if="auth.state.user.max_sites" class="mt-3.5 h-1.5 w-full overflow-hidden rounded-full bg-white/[0.06]">
            <div
              class="h-full rounded-full bg-indigo-500 transition-all"
              :style="{ width: `${Math.min(100, (auth.state.user.sites_count / auth.state.user.max_sites) * 100)}%` }"
            />
          </div>
        </SpotlightCard>

        <SpotlightCard spotlight-color="rgba(6, 182, 212, 0.16)" class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-6">
          <div class="font-mono-accent text-[11px] uppercase tracking-wider text-zinc-500">ИИ-генерации</div>
          <div class="mt-2 flex items-baseline gap-2">
            <span class="font-mono-accent text-2xl font-bold text-white">{{ auth.state.user.ai_generations_used }}</span>
            <span class="text-sm text-zinc-400">/ {{ auth.state.user.ai_generations_limit }} в мес</span>
          </div>
          <div class="mt-3.5 h-1.5 w-full overflow-hidden rounded-full bg-white/[0.06]">
            <div
              class="h-full rounded-full bg-cyan-400 transition-all"
              :style="{
                width: `${Math.min(100, (auth.state.user.ai_generations_used / auth.state.user.ai_generations_limit) * 100)}%`,
              }"
            />
          </div>
        </SpotlightCard>
      </div>

      <!-- Error banner -->
      <div v-if="error" class="mb-6 flex items-center justify-between rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-300">
        <span>{{ error }}</span>
        <router-link to="/billing" class="font-semibold underline">Тарифы</router-link>
      </div>

      <!-- AI Assistant Wizard / Quick Generator -->
      <SpotlightCard class="mb-10 rounded-2xl border border-white/[0.1] bg-[#0c0d12]/90 p-6 backdrop-blur-xl sm:p-8">
        <div class="mb-6 flex flex-col justify-between gap-4 md:flex-row md:items-center">
          <div>
            <div class="font-mono-accent text-xs uppercase tracking-wider text-indigo-400">Помощник генерации</div>
            <h2 class="mt-1 text-2xl font-semibold tracking-tight text-white">Создать сайт с ИИ и Vue Bits</h2>
          </div>
          <RubberSegment v-model="generatorMode" :options="generatorModeOptions" accent-color="#6366f1" size="sm" />
        </div>

        <AiAssistantWizard
          v-if="generatorMode === 'wizard'"
          :loading="generating"
          @generate="generateFromWizard"
        />

        <div v-else>
          <div class="mb-4 flex flex-wrap items-center justify-end gap-2">
            <RubberSegment v-model="quickModel" :options="quickModelOptions" accent-color="#6366f1" size="sm" />
            <RubberSegment v-model="aiStyle" :options="styleOptions" accent-color="#6366f1" size="sm" />
          </div>
          <form @submit.prevent="generateWithAi" class="flex flex-col gap-3 sm:flex-row">
            <input
              v-model="aiPrompt"
              type="text"
              placeholder="Например: Уютная кофейня в центре Москвы с завтраками и доставкой зерна..."
              class="flex-1 rounded-full border border-white/10 bg-black/50 px-5 py-3.5 text-sm text-white placeholder-zinc-500 outline-none transition focus:border-indigo-500"
            />
            <button
              type="submit"
              :disabled="generating || !aiPrompt.trim()"
              class="inline-flex items-center justify-center gap-2 rounded-full bg-white px-7 py-3.5 text-sm font-semibold text-zinc-950 shadow-[0_0_30px_rgba(255,255,255,0.14)] transition hover:bg-zinc-200 disabled:opacity-50"
            >
              <Wand2 class="h-4 w-4" />
              {{ generating ? 'Генерирую...' : 'Создать с ИИ' }}
            </button>
          </form>
        </div>
      </SpotlightCard>

      <!-- Sites Grid -->
      <div v-if="loading" class="py-12 text-center text-sm text-zinc-400">Загрузка проектов...</div>

      <div
        v-else-if="sites.length === 0"
        class="rounded-2xl border border-dashed border-white/10 bg-white/[0.01] p-12 text-center text-sm text-zinc-400"
      >
        У вас пока нет сайтов. Опишите задачу выше или выберите готовый шаблон.
      </div>

      <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        <SpotlightCard
          v-for="site in sites"
          :key="site.id"
          class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-5"
        >
          <div class="flex h-full flex-col justify-between">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div class="min-w-0">
                  <h3 class="truncate font-semibold text-white">{{ site.title }}</h3>
                  <p class="font-mono-accent mt-0.5 truncate text-[11px] text-zinc-400">
                    /s/{{ site.slug }} • {{ site.blocks.length }} блоков
                  </p>
                </div>
                <span
                  class="shrink-0 rounded-full px-2.5 py-0.5 text-[11px] font-semibold"
                  :class="
                    site.is_published
                      ? 'bg-emerald-500/15 text-emerald-300'
                      : 'bg-white/[0.06] text-zinc-400'
                  "
                >
                  {{ site.is_published ? 'Опубликован' : 'Черновик' }}
                </span>
              </div>

              <!-- Mini color preview bar -->
              <div
                class="mt-4 flex h-24 items-center justify-between rounded-xl border border-white/10 px-4"
                :style="{ backgroundColor: site.theme.bgColor, color: site.theme.textColor }"
              >
                <span class="truncate text-sm font-semibold">{{ site.title }}</span>
                <span
                  class="h-5 w-5 shrink-0 rounded-full ring-2 ring-white/20"
                  :style="{ backgroundColor: site.theme.primaryColor }"
                />
              </div>
            </div>

            <div class="mt-5 flex flex-wrap items-center justify-between gap-2 border-t border-white/[0.07] pt-4">
              <div class="flex items-center gap-2">
                <router-link
                  :to="`/editor/${site.id}`"
                  class="inline-flex items-center gap-1.5 rounded-full bg-white px-3.5 py-1.5 text-xs font-semibold text-zinc-950 transition hover:bg-zinc-200"
                >
                  <Pencil class="h-3.5 w-3.5" />
                  Редактор
                </router-link>
                <button
                  @click="togglePublish(site)"
                  class="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] px-3 py-1.5 text-xs font-medium text-zinc-200 transition hover:bg-white/[0.08]"
                >
                  <Globe class="h-3.5 w-3.5" />
                  {{ site.is_published ? 'Снять' : 'Опубликовать' }}
                </button>
              </div>

              <div class="flex items-center gap-1.5">
                <a
                  v-if="site.is_published"
                  :href="`/s/${site.slug}`"
                  target="_blank"
                  class="rounded-full border border-white/10 p-1.5 text-zinc-300 hover:bg-white/[0.06] hover:text-white"
                  title="Открыть сайт"
                >
                  <ExternalLink class="h-4 w-4" />
                </a>
                <button
                  @click="deleteSite(site)"
                  class="rounded-full border border-white/10 p-1.5 text-zinc-400 hover:border-rose-500/40 hover:text-rose-400"
                  title="Удалить"
                >
                  <Trash2 class="h-4 w-4" />
                </button>
              </div>
            </div>
          </div>
        </SpotlightCard>
      </div>
    </div>
  </div>
</template>
