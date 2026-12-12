<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { Crown, Eye, Lock, Sparkles, X } from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import { useAuthStore } from '@/stores/auth'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import PreviewIframe from '@/components/PreviewIframe.vue'
import type { SiteItem, TemplateItem } from '@/types/site'

const auth = useAuthStore()
const router = useRouter()

const templates = ref<TemplateItem[]>([])
const selectedCategory = ref('Все')
const searchQuery = ref('')
const previewTpl = ref<TemplateItem | null>(null)
const previewViewport = ref<'desktop' | 'tablet' | 'mobile'>('desktop')
const previewViewportOptions = [
  { value: 'desktop', label: 'Десктоп' },
  { value: 'tablet', label: 'Планшет' },
  { value: 'mobile', label: 'Мобайл 375px' },
]
const creatingId = ref<string | null>(null)
const error = ref('')

onMounted(async () => {
  const res = await apiFetch<{ templates: TemplateItem[] }>('/templates')
  templates.value = res.templates
})

const categoryOptions = computed(() => {
  const cats = Array.from(new Set(templates.value.map((t) => t.category)))
  return ['Все', ...cats].map((c) => ({ value: c, label: c }))
})

const filteredTemplates = computed(() => {
  const q = searchQuery.value.trim().toLowerCase()
  return templates.value.filter((t) => {
    const matchCat = selectedCategory.value === 'Все' || t.category === selectedCategory.value
    const matchQ = !q || t.name.toLowerCase().includes(q) || t.description.toLowerCase().includes(q) || t.category.toLowerCase().includes(q)
    return matchCat && matchQ
  })
})

function extractPreviewImage(tpl: TemplateItem): string | null {
  for (const blk of tpl.blocks || []) {
    if (blk.type === 'hero' && typeof blk.data?.image === 'string' && blk.data.image.startsWith('http')) {
      return blk.data.image
    }
    if (blk.type === 'section' && typeof blk.data?.html === 'string') {
      const m = blk.data.html.match(/<img[^>]+src=["'](https?:\/\/[^"']+)["']/i)
      if (m) return m[1]
    }
  }
  return null
}

function isLocked(tpl: TemplateItem) {
  if (tpl.tier === 'free') return false
  return !auth.state.user?.allow_premium_templates
}

async function useTemplate(tpl: TemplateItem) {
  error.value = ''
  if (!auth.state.user) {
    router.push('/auth?mode=register')
    return
  }
  if (isLocked(tpl)) {
    router.push('/billing')
    return
  }
  creatingId.value = tpl.id
  try {
    const res = await apiFetch<{ site: SiteItem }>('/sites', {
      method: 'POST',
      body: JSON.stringify({ title: tpl.name.split('—')[0].trim(), template_id: tpl.id }),
    })
    await auth.fetchMe()
    router.push(`/editor/${res.site.id}`)
  } catch (err: any) {
    error.value = err.message
  } finally {
    creatingId.value = null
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
          <div class="font-mono-accent text-xs uppercase tracking-widest text-indigo-400">Библиотека ({{ templates.length }})</div>
          <h1 class="mt-1 text-3xl font-semibold tracking-tight text-white sm:text-4xl">Галерея шаблонов</h1>
          <p class="mt-2 text-sm text-zinc-400">
            Выберите готовый дизайн под вашу нишу и настройте блоки или тексты в редакторе
          </p>
        </div>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Поиск по шаблонам и нишам..."
          class="w-full rounded-full border border-white/10 bg-[#0c0d12] px-4 py-2.5 text-sm text-white placeholder:text-zinc-500 outline-none focus:border-indigo-500 md:w-72"
        />
      </div>

      <div v-if="error" class="mb-6 rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-300">
        {{ error }}
      </div>

      <!-- Category filters (RubberSegment) -->
      <div class="mb-8 overflow-x-auto pb-2">
        <RubberSegment
          v-if="categoryOptions.length"
          v-model="selectedCategory"
          :options="categoryOptions"
          accent-color="#6366f1"
        />
      </div>

      <!-- Templates Grid -->
      <div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        <SpotlightCard
          v-for="tpl in filteredTemplates"
          :key="tpl.id"
          class="overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02]"
        >
          <div class="flex h-full flex-col justify-between">
            <div>
              <div
                class="relative flex h-48 flex-col justify-between overflow-hidden p-5"
                :style="{ backgroundColor: tpl.theme.bgColor, color: tpl.theme.textColor }"
              >
                <img
                  v-if="extractPreviewImage(tpl)"
                  :src="extractPreviewImage(tpl)!"
                  :alt="tpl.name"
                  loading="lazy"
                  class="pointer-events-none absolute inset-0 h-full w-full object-cover opacity-35 transition duration-500 group-hover:scale-105"
                />
                <div
                  v-if="extractPreviewImage(tpl)"
                  class="pointer-events-none absolute inset-0"
                  :style="{
                    background: `linear-gradient(180deg, ${tpl.theme.bgColor}aa 0%, ${tpl.theme.bgColor}dd 65%, ${tpl.theme.bgColor} 100%)`,
                  }"
                />
                <div class="relative z-10 flex items-center justify-between">
                  <span class="rounded-full bg-black/45 px-2.5 py-0.5 text-[11px] font-semibold text-white backdrop-blur">
                    {{ tpl.category }}
                  </span>
                  <span
                    v-if="tpl.tier === 'pro'"
                    class="font-mono-accent inline-flex items-center gap-1 rounded-full bg-amber-400 px-2.5 py-0.5 text-[11px] font-bold text-zinc-950"
                  >
                    <Crown class="h-3 w-3" /> PRO
                  </span>
                  <span v-else class="font-mono-accent rounded-full bg-emerald-500/25 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-300">
                    FREE
                  </span>
                </div>
                <div class="relative z-10 flex items-end justify-between gap-3">
                  <div>
                    <div class="text-lg font-bold leading-snug">{{ tpl.name }}</div>
                    <div class="font-mono-accent mt-1 text-[11px] opacity-80">{{ tpl.blocks.length }} блоков</div>
                  </div>
                  <span
                    class="h-3.5 w-3.5 shrink-0 rounded-full ring-2 ring-white/25"
                    :style="{ backgroundColor: tpl.theme.primaryColor }"
                    title="Акцентный цвет"
                  />
                </div>
              </div>

              <div class="p-5">
                <p class="text-sm text-zinc-400">{{ tpl.description }}</p>
              </div>
            </div>

            <div class="flex items-center gap-2 border-t border-white/[0.07] p-4">
              <button
                @click="previewTpl = tpl"
                class="inline-flex flex-1 items-center justify-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] py-2.5 text-xs font-semibold text-zinc-200 transition hover:bg-white/[0.08]"
              >
                <Eye class="h-3.5 w-3.5" />
                Предпросмотр
              </button>
              <button
                @click="useTemplate(tpl)"
                :disabled="creatingId === tpl.id"
                class="inline-flex flex-1 items-center justify-center gap-1.5 rounded-full py-2.5 text-xs font-semibold transition"
                :class="
                  isLocked(tpl)
                    ? 'bg-amber-400 text-zinc-950 hover:bg-amber-300'
                    : 'bg-white text-zinc-950 hover:bg-zinc-200'
                "
              >
                <Lock v-if="isLocked(tpl)" class="h-3.5 w-3.5" />
                <Sparkles v-else class="h-3.5 w-3.5" />
                {{ isLocked(tpl) ? 'Нужен PRO' : creatingId === tpl.id ? 'Создаю...' : 'Выбрать' }}
              </button>
            </div>
          </div>
        </SpotlightCard>
      </div>

      <!-- Preview Modal -->
      <div v-if="previewTpl" class="fixed inset-0 z-50 flex flex-col bg-[#060608]/95 backdrop-blur-xl">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-white/[0.08] px-6 py-3.5">
          <div>
            <h3 class="font-semibold text-white">{{ previewTpl.name }}</h3>
            <p class="text-xs text-zinc-400">{{ previewTpl.category }}</p>
          </div>
          <div class="flex items-center gap-3">
            <RubberSegment v-model="previewViewport" :options="previewViewportOptions" size="sm" accent-color="#6366f1" />
            <button
              @click="useTemplate(previewTpl)"
              class="rounded-full bg-white px-5 py-2 text-xs font-semibold text-zinc-950 hover:bg-zinc-200"
            >
              {{ isLocked(previewTpl) ? 'Перейти на PRO' : 'Использовать шаблон' }}
            </button>
            <button @click="previewTpl = null" class="rounded-full border border-white/15 p-2 text-zinc-300 hover:text-white">
              <X class="h-4 w-4" />
            </button>
          </div>
        </div>
        <div class="flex-1 overflow-hidden p-3 sm:p-5">
          <PreviewIframe
            :site="{ title: previewTpl.name, theme: previewTpl.theme, blocks: previewTpl.blocks }"
            :viewport="previewViewport"
          />
        </div>
      </div>
    </div>
  </div>
</template>
