<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { buildSiteDocument } from '@/utils/siteDocument'
import type { SiteBlock, SiteTheme } from '@/types/site'

const props = withDefaults(
  defineProps<{
    site: { title: string; theme: SiteTheme; blocks: SiteBlock[] }
    viewport?: 'desktop' | 'tablet' | 'mobile'
    editorMode?: boolean
    selectedBlockId?: string | null
  }>(),
  {
    viewport: 'desktop',
    editorMode: false,
    selectedBlockId: null,
  },
)

const emit = defineEmits<{
  (e: 'selectBlock', blockId: string): void
  (e: 'inlineEdit', payload: { blockId: string; slotIndex: number; text: string }): void
}>()

const iframeRef = ref<HTMLIFrameElement | null>(null)
const scrollY = ref(0)
const renderedDoc = ref(
  buildSiteDocument(props.site, {
    editorMode: props.editorMode,
    selectedBlockId: props.selectedBlockId,
    initialScrollY: 0,
  }),
)

let rebuildTimer: ReturnType<typeof setTimeout> | null = null

function rebuildNow() {
  renderedDoc.value = buildSiteDocument(props.site, {
    editorMode: props.editorMode,
    selectedBlockId: props.selectedBlockId,
    initialScrollY: scrollY.value,
  })
}

watch(
  () => [props.site.blocks, props.site.title, props.site.theme.heroEffect, props.site.theme.cardEffect],
  () => {
    if (rebuildTimer) clearTimeout(rebuildTimer)
    rebuildTimer = setTimeout(rebuildNow, 120)
  },
  { deep: true },
)

watch(
  () => [
    props.site.theme.primaryColor,
    props.site.theme.bgColor,
    props.site.theme.surfaceColor,
    props.site.theme.textColor,
    props.site.theme.mutedColor,
    props.site.theme.borderRadius,
    props.site.theme.fontFamily,
    props.site.theme.fontDisplay,
  ],
  () => {
    const win = iframeRef.value?.contentWindow
    if (!win) return
    const t = props.site.theme
    const fontBody = (t.fontFamily || 'Inter').split(',')[0].trim().replace(/['"]/g, '') || 'Inter'
    const fontDisplay = (t.fontDisplay || 'Inter').replace(/['"]/g, '')
    win.postMessage(
      {
        type: 'siteforge:theme',
        vars: {
          '--primary': t.primaryColor,
          '--bg': t.bgColor,
          '--surface': t.surfaceColor,
          '--text': t.textColor,
          '--muted': t.mutedColor,
          '--radius': t.borderRadius,
          '--font-body': `'${fontBody}', Inter, system-ui, sans-serif`,
          '--font-display': `'${fontDisplay}', Georgia, sans-serif`,
        },
      },
      '*',
    )
  },
)

watch(
  () => props.selectedBlockId,
  (id) => {
    if (!props.editorMode || !id) return
    iframeRef.value?.contentWindow?.postMessage({ type: 'siteforge:highlight', blockId: id }, '*')
  },
)

function onWindowMessage(ev: MessageEvent) {
  if (!ev.data || typeof ev.data !== 'object') return
  if (ev.data.type === 'siteforge:select' && typeof ev.data.blockId === 'string') {
    emit('selectBlock', ev.data.blockId)
  } else if (
    ev.data.type === 'siteforge:inlineEdit' &&
    typeof ev.data.blockId === 'string' &&
    typeof ev.data.slotIndex === 'number' &&
    typeof ev.data.text === 'string'
  ) {
    emit('inlineEdit', {
      blockId: ev.data.blockId,
      slotIndex: ev.data.slotIndex,
      text: ev.data.text,
    })
  } else if (ev.data.type === 'siteforge:scroll' && typeof ev.data.y === 'number') {
    scrollY.value = ev.data.y
  }
}

onMounted(() => {
  window.addEventListener('message', onWindowMessage)
})

onBeforeUnmount(() => {
  if (rebuildTimer) clearTimeout(rebuildTimer)
  window.removeEventListener('message', onWindowMessage)
})
</script>

<template>
  <div class="flex h-full w-full items-start justify-center overflow-auto">
    <div
      v-if="viewport === 'mobile'"
      class="my-2 flex h-[760px] max-h-[calc(100%-1rem)] w-[375px] shrink-0 flex-col overflow-hidden rounded-[36px] border-[10px] border-zinc-800 bg-black shadow-2xl"
    >
      <iframe
        ref="iframeRef"
        :srcdoc="renderedDoc"
        class="h-full w-full border-0 bg-white"
        sandbox="allow-scripts allow-forms"
        title="Мобильный предпросмотр (375px)"
      />
    </div>
    <div
      v-else-if="viewport === 'tablet'"
      class="my-2 flex h-[820px] max-h-[calc(100%-1rem)] w-[768px] max-w-full shrink-0 flex-col overflow-hidden rounded-[24px] border-[8px] border-zinc-800 bg-black shadow-2xl"
    >
      <iframe
        ref="iframeRef"
        :srcdoc="renderedDoc"
        class="h-full w-full border-0 bg-white"
        sandbox="allow-scripts allow-forms"
        title="Планшетный предпросмотр (768px)"
      />
    </div>
    <iframe
      v-else
      ref="iframeRef"
      :srcdoc="renderedDoc"
      class="h-full w-full border-0 bg-white"
      sandbox="allow-scripts allow-forms"
      title="Предпросмотр сайта"
    />
  </div>
</template>
