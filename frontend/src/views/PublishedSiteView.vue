<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { Sparkles } from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import SiteBlockRenderer from '@/components/blocks/SiteBlockRenderer.vue'
import type { SiteItem } from '@/types/site'

const route = useRoute()
const site = ref<SiteItem | null>(null)
const showWatermark = ref(false)
const loading = ref(true)
const notFound = ref(false)

onMounted(async () => {
  try {
    const res = await apiFetch<{ site: SiteItem; show_watermark: boolean }>(
      `/public/sites/${route.params.slug}`,
    )
    site.value = res.site
    showWatermark.value = res.show_watermark
    document.title = res.site.title
  } catch {
    notFound.value = true
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div v-if="loading" class="flex min-h-screen items-center justify-center bg-slate-950 text-sm text-slate-400">
    Загрузка сайта...
  </div>

  <div v-else-if="notFound" class="flex min-h-screen flex-col items-center justify-center bg-slate-950 px-4 text-center">
    <h1 class="text-2xl font-bold text-white">Сайт не найден или снят с публикации</h1>
    <router-link to="/" class="mt-4 text-sm font-semibold text-indigo-400 hover:underline">
      Создать свой сайт на SiteForge AI
    </router-link>
  </div>

  <div v-else-if="site" class="min-h-screen" :style="{ backgroundColor: site.theme.bgColor }">
    <SiteBlockRenderer
      v-for="blk in site.blocks"
      :key="blk.id"
      :block="blk"
      :theme="site.theme"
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
