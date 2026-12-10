<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { Sparkles } from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import { buildSiteDocument } from '@/utils/siteDocument'
import type { SiteItem } from '@/types/site'

const route = useRoute()
const site = ref<SiteItem | null>(null)
const serverRenderedHtml = ref<string | null>(null)
const showWatermark = ref(false)
const loading = ref(true)
const notFound = ref(false)

onMounted(async () => {
  try {
    const res = await apiFetch<{ site: SiteItem; show_watermark: boolean; rendered_html?: string }>(
      `/public/sites/${route.params.slug}`,
    )
    site.value = res.site
    serverRenderedHtml.value = res.rendered_html || null
    showWatermark.value = res.show_watermark
    document.title = res.site.title
  } catch {
    notFound.value = true
  } finally {
    loading.value = false
  }
})

const htmlDoc = computed(() => {
  if (serverRenderedHtml.value) return serverRenderedHtml.value
  if (!site.value) return ''
  return buildSiteDocument(site.value)
})
</script>

<template>
  <div v-if="loading" class="flex min-h-screen items-center justify-center bg-[#060608] text-sm text-zinc-400">
    Загрузка сайта...
  </div>

  <div v-else-if="notFound" class="flex min-h-screen flex-col items-center justify-center bg-[#060608] px-4 text-center">
    <h1 class="text-2xl font-bold text-white">Сайт не найден или снят с публикации</h1>
    <router-link to="/" class="mt-4 text-sm font-semibold text-indigo-400 hover:underline">
      Создать свой сайт на SiteForge AI
    </router-link>
  </div>

  <div v-else-if="site" class="relative h-screen w-screen overflow-hidden">
    <iframe
      :srcdoc="htmlDoc"
      class="h-full w-full border-0"
      sandbox="allow-scripts allow-forms"
      :title="site.title"
    />

    <router-link
      v-if="showWatermark"
      to="/"
      class="fixed bottom-4 right-4 z-50 inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-slate-950/90 px-3.5 py-2 text-xs font-semibold text-white shadow-xl backdrop-blur"
    >
      <Sparkles class="h-3.5 w-3.5 text-indigo-400" />
      Сделано на SiteForge AI
    </router-link>
  </div>
</template>
