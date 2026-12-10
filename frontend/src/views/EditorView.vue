<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import {
  ArrowLeft,
  ArrowUp,
  ArrowDown,
  Trash2,
  Plus,
  Save,
  Globe,
  ExternalLink,
  Wand2,
  Sparkles,
  Download,
  X,
} from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import { useAuthStore } from '@/stores/auth'
import SiteBlockRenderer from '@/components/blocks/SiteBlockRenderer.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import type { BlockPreset, SiteBlock, SiteItem } from '@/types/site'

const viewportOptions = [
  { value: 'desktop', label: 'Десктоп' },
  { value: 'mobile', label: 'Мобайл' },
]

const leftTabOptions = [
  { value: 'blocks', label: 'Блоки' },
  { value: 'theme', label: 'Стиль' },
  { value: 'ai', label: 'ИИ' },
]

const route = useRoute()
const auth = useAuthStore()

const site = ref<SiteItem | null>(null)
const presets = ref<BlockPreset[]>([])
const selectedBlockId = ref<string | null>(null)
const leftTab = ref<'blocks' | 'theme' | 'ai'>('blocks')
const viewport = ref<'desktop' | 'mobile'>('desktop')
const showBlockModal = ref(false)

const loading = ref(true)
const saving = ref(false)
const publishing = ref(false)
const aiLoading = ref(false)
const blockAiLoading = ref(false)
const statusMsg = ref('')
const errorMsg = ref('')

const fullAiPrompt = ref('')
const blockAiInstruction = ref('')

const selectedBlock = computed<SiteBlock | null>(() => {
  if (!site.value || !selectedBlockId.value) return null
  return site.value.blocks.find((b) => b.id === selectedBlockId.value) || null
})

onMounted(async () => {
  loading.value = true
  try {
    const id = route.params.id
    const [siteRes, tplRes] = await Promise.all([
      apiFetch<{ site: SiteItem }>(`/sites/${id}`),
      apiFetch<{ block_presets: BlockPreset[] }>('/templates'),
    ])
    site.value = siteRes.site
    presets.value = tplRes.block_presets
    if (site.value.blocks.length > 0) {
      selectedBlockId.value = site.value.blocks[0].id
    }
  } catch (err: any) {
    errorMsg.value = err.message
  } finally {
    loading.value = false
  }
})

function flashStatus(msg: string) {
  statusMsg.value = msg
  setTimeout(() => {
    if (statusMsg.value === msg) statusMsg.value = ''
  }, 3000)
}

async function saveSite() {
  if (!site.value) return
  errorMsg.value = ''
  saving.value = true
  try {
    const res = await apiFetch<{ site: SiteItem }>(`/sites/${site.value.id}`, {
      method: 'PUT',
      body: JSON.stringify({
        title: site.value.title,
        slug: site.value.slug,
        theme: site.value.theme,
        blocks: site.value.blocks,
      }),
    })
    site.value = res.site
    flashStatus('Изменения сохранены')
  } catch (err: any) {
    errorMsg.value = err.message
  } finally {
    saving.value = false
  }
}

async function togglePublish() {
  if (!site.value) return
  errorMsg.value = ''
  publishing.value = true
  try {
    await saveSite()
    const ep = site.value.is_published ? `/sites/${site.value.id}/unpublish` : `/sites/${site.value.id}/publish`
    const res = await apiFetch<{ site: SiteItem }>(ep, { method: 'POST' })
    site.value = res.site
    flashStatus(res.site.is_published ? 'Сайт опубликован!' : 'Сайт снят с публикации')
  } catch (err: any) {
    errorMsg.value = err.message
  } finally {
    publishing.value = false
  }
}

function addBlockFromPreset(preset: BlockPreset) {
  if (!site.value) return
  const maxBlocks = auth.state.user?.max_blocks_per_site
  if (maxBlocks !== null && maxBlocks !== undefined && site.value.blocks.length >= maxBlocks) {
    errorMsg.value = `На вашем тарифе доступно до ${maxBlocks} блоков. Обновите подписку для безлимита!`
    showBlockModal.value = false
    return
  }
  const newBlock: SiteBlock = {
    id: `blk_${Math.random().toString(36).slice(2, 10)}`,
    type: preset.type,
    data: JSON.parse(JSON.stringify(preset.default_data)),
  }
  site.value.blocks.push(newBlock)
  selectedBlockId.value = newBlock.id
  showBlockModal.value = false
}

function moveBlock(index: number, delta: number) {
  if (!site.value) return
  const target = index + delta
  if (target < 0 || target >= site.value.blocks.length) return
  const arr = site.value.blocks
  const [item] = arr.splice(index, 1)
  arr.splice(target, 0, item)
}

function removeBlock(index: number) {
  if (!site.value) return
  const removed = site.value.blocks.splice(index, 1)[0]
  if (selectedBlockId.value === removed?.id) {
    selectedBlockId.value = site.value.blocks[0]?.id || null
  }
}

async function regenerateWholeSite() {
  if (!site.value || !fullAiPrompt.value.trim()) return
  errorMsg.value = ''
  aiLoading.value = true
  try {
    const res = await apiFetch<{ generated: { title: string; theme: any; blocks: SiteBlock[] } }>(
      '/ai/generate-site',
      {
        method: 'POST',
        body: JSON.stringify({ prompt: fullAiPrompt.value.trim() }),
      },
    )
    site.value.theme = res.generated.theme
    site.value.blocks = res.generated.blocks
    selectedBlockId.value = site.value.blocks[0]?.id || null
    await auth.fetchMe()
    flashStatus('ИИ обновил структуру сайта! Нажмите «Сохранить».')
  } catch (err: any) {
    errorMsg.value = err.message
  } finally {
    aiLoading.value = false
  }
}

async function rewriteSelectedBlock() {
  if (!selectedBlock.value || !blockAiInstruction.value.trim()) return
  errorMsg.value = ''
  blockAiLoading.value = true
  try {
    const res = await apiFetch<{ data: Record<string, any> }>('/ai/rewrite-block', {
      method: 'POST',
      body: JSON.stringify({
        block_type: selectedBlock.value.type,
        instruction: blockAiInstruction.value.trim(),
        current_data: selectedBlock.value.data,
      }),
    })
    selectedBlock.value.data = res.data
    blockAiInstruction.value = ''
    await auth.fetchMe()
    flashStatus('Блок обновлён с ИИ!')
  } catch (err: any) {
    errorMsg.value = err.message
  } finally {
    blockAiLoading.value = false
  }
}

async function exportHtml() {
  if (!site.value) return
  errorMsg.value = ''
  try {
    const res = await apiFetch<{ html: string; filename: string }>(`/sites/${site.value.id}/export-html`)
    const blob = new Blob([res.html], { type: 'text/html;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = res.filename
    a.click()
    URL.revokeObjectURL(url)
  } catch (err: any) {
    errorMsg.value = err.message
  }
}

function getBlockLabel(type: string) {
  return presets.value.find((p) => p.type === type)?.label || type
}
</script>

<template>
  <div v-if="loading" class="flex h-screen items-center justify-center bg-[#060608] text-sm text-zinc-400">
    Загрузка редактора...
  </div>

  <div v-else-if="site" class="flex h-screen flex-col overflow-hidden bg-[#060608]">
    <!-- Top Editor Toolbar -->
    <header class="flex flex-wrap items-center justify-between gap-3 border-b border-white/[0.08] bg-[#0c0d12]/90 px-4 py-2.5 backdrop-blur-xl">
      <div class="flex items-center gap-3">
        <router-link
          to="/dashboard"
          class="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] px-3 py-1.5 text-xs font-medium text-zinc-300 transition hover:border-white/20 hover:text-white"
        >
          <ArrowLeft class="h-3.5 w-3.5" />
          Проекты
        </router-link>
        <input
          v-model="site.title"
          class="rounded-lg border border-transparent bg-transparent px-2 py-1 text-sm font-semibold text-white outline-none hover:border-white/15 focus:border-indigo-500"
        />
        <span v-if="statusMsg" class="rounded-full bg-emerald-500/15 px-3 py-0.5 text-xs font-medium text-emerald-300">
          {{ statusMsg }}
        </span>
        <span v-if="errorMsg" class="rounded-full bg-rose-500/15 px-3 py-0.5 text-xs font-medium text-rose-300">
          {{ errorMsg }}
        </span>
      </div>

      <div class="flex items-center gap-2">
        <div class="hidden sm:block">
          <RubberSegment
            v-model="viewport"
            :options="viewportOptions"
            size="sm"
            accent-color="#6366f1"
          />
        </div>

        <button
          v-if="auth.state.user?.allow_html_export"
          @click="exportHtml"
          class="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] px-3.5 py-1.5 text-xs font-medium text-zinc-200 hover:bg-white/[0.08]"
        >
          <Download class="h-3.5 w-3.5" />
          HTML
        </button>

        <button
          @click="saveSite"
          :disabled="saving"
          class="inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-white/[0.05] px-4 py-1.5 text-xs font-semibold text-white hover:bg-white/[0.1]"
        >
          <Save class="h-3.5 w-3.5" />
          {{ saving ? 'Сохраняю...' : 'Сохранить' }}
        </button>

        <button
          @click="togglePublish"
          :disabled="publishing"
          class="inline-flex items-center gap-1.5 rounded-full px-4 py-1.5 text-xs font-semibold transition"
          :class="site.is_published ? 'bg-emerald-500 text-zinc-950 hover:bg-emerald-400' : 'bg-white text-zinc-950 hover:bg-zinc-200'"
        >
          <Globe class="h-3.5 w-3.5" />
          {{ site.is_published ? 'Опубликован' : 'Опубликовать' }}
        </button>

        <a
          v-if="site.is_published"
          :href="`/s/${site.slug}`"
          target="_blank"
          class="inline-flex items-center gap-1 rounded-full border border-emerald-500/40 bg-emerald-500/10 px-3 py-1.5 text-xs font-medium text-emerald-300 hover:bg-emerald-500/20"
        >
          <ExternalLink class="h-3.5 w-3.5" />
          Открыть
        </a>
      </div>
    </header>

    <!-- Main 3-column workspace -->
    <div class="flex flex-1 overflow-hidden">
      <!-- Left Panel: Blocks / Theme / AI -->
      <aside class="flex w-72 shrink-0 flex-col border-r border-white/[0.08] bg-[#0c0d12]/80">
        <div class="flex justify-center border-b border-white/[0.08] p-2.5">
          <RubberSegment
            v-model="leftTab"
            :options="leftTabOptions"
            size="sm"
            accent-color="#6366f1"
          />
        </div>

        <!-- Tab: Blocks -->
        <div v-if="leftTab === 'blocks'" class="flex-1 overflow-y-auto p-3">
          <button
            @click="showBlockModal = true"
            class="mb-3 flex w-full items-center justify-center gap-1.5 rounded-full bg-white py-2.5 text-xs font-semibold text-zinc-950 hover:bg-zinc-200"
          >
            <Plus class="h-4 w-4" /> Добавить блок
          </button>

          <div class="space-y-2">
            <div
              v-for="(blk, idx) in site.blocks"
              :key="blk.id"
              @click="selectedBlockId = blk.id"
              class="flex cursor-pointer items-center justify-between rounded-xl border p-2.5 text-xs transition"
              :class="
                selectedBlockId === blk.id
                  ? 'border-indigo-500/70 bg-indigo-500/15 text-white'
                  : 'border-white/[0.07] bg-white/[0.02] text-zinc-300 hover:border-white/15'
              "
            >
              <span class="truncate font-medium">{{ idx + 1 }}. {{ getBlockLabel(blk.type) }}</span>
              <div class="flex items-center gap-1">
                <button @click.stop="moveBlock(idx, -1)" class="rounded p-1 hover:bg-slate-800" title="Вверх">
                  <ArrowUp class="h-3 w-3" />
                </button>
                <button @click.stop="moveBlock(idx, 1)" class="rounded p-1 hover:bg-slate-800" title="Вниз">
                  <ArrowDown class="h-3 w-3" />
                </button>
                <button @click.stop="removeBlock(idx)" class="rounded p-1 text-rose-400 hover:bg-slate-800" title="Удалить">
                  <Trash2 class="h-3 w-3" />
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- Tab: Theme -->
        <div v-else-if="leftTab === 'theme'" class="flex-1 space-y-4 overflow-y-auto p-4 text-xs">
          <div>
            <label class="mb-1 block text-slate-400">Акцентный цвет</label>
            <div class="flex items-center gap-2">
              <input v-model="site.theme.primaryColor" type="color" class="h-8 w-10 rounded bg-transparent" />
              <input v-model="site.theme.primaryColor" type="text" class="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 text-white" />
            </div>
          </div>
          <div>
            <label class="mb-1 block text-slate-400">Фон страницы</label>
            <div class="flex items-center gap-2">
              <input v-model="site.theme.bgColor" type="color" class="h-8 w-10 rounded bg-transparent" />
              <input v-model="site.theme.bgColor" type="text" class="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 text-white" />
            </div>
          </div>
          <div>
            <label class="mb-1 block text-slate-400">Фон карточек</label>
            <div class="flex items-center gap-2">
              <input v-model="site.theme.surfaceColor" type="color" class="h-8 w-10 rounded bg-transparent" />
              <input v-model="site.theme.surfaceColor" type="text" class="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 text-white" />
            </div>
          </div>
          <div>
            <label class="mb-1 block text-slate-400">Цвет текста</label>
            <div class="flex items-center gap-2">
              <input v-model="site.theme.textColor" type="color" class="h-8 w-10 rounded bg-transparent" />
              <input v-model="site.theme.textColor" type="text" class="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 text-white" />
            </div>
          </div>
          <div>
            <label class="mb-1 block text-slate-400">Скругление углов</label>
            <select v-model="site.theme.borderRadius" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
              <option value="4px">Строгое (4px)</option>
              <option value="12px">Среднее (12px)</option>
              <option value="16px">Мягкое (16px)</option>
              <option value="24px">Большое (24px)</option>
            </select>
          </div>
          <div>
            <label class="mb-1 block text-slate-400">Шрифт</label>
            <select v-model="site.theme.fontFamily" class="w-full rounded-lg border border-white/10 bg-[#060608] px-3 py-2 text-white">
              <option value="Inter, system-ui, sans-serif">Современный (Inter)</option>
              <option value="'JetBrains Mono', ui-monospace, monospace">Моно (JetBrains Mono)</option>
              <option value="Georgia, serif">Классический (Serif)</option>
            </select>
          </div>

          <div class="border-t border-slate-800 pt-4">
            <div class="mb-2.5 text-[11px] font-semibold uppercase tracking-wider text-indigo-400">
              Эффекты (Vue Bits)
            </div>
            <div class="space-y-3">
              <div>
                <label class="mb-1 block text-slate-400">Фон первого экрана</label>
                <select v-model="site.theme.heroEffect" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="none">Без эффекта</option>
                  <option value="aurora">Aurora (Северное сияние)</option>
                  <option value="particles">Particles (Частицы)</option>
                  <option value="aurora-particles">Aurora + Частицы</option>
                  <option value="liquid-circles">Liquid Circles (3D-орбиты)</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Анимация заголовков</label>
                <select v-model="site.theme.textEffect" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="none">Без анимации</option>
                  <option value="blur">BlurText + Shiny</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Эффект карточек</label>
                <select v-model="site.theme.cardEffect" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="none">Обычные</option>
                  <option value="spotlight">Spotlight (Свет за курсором)</option>
                  <option value="shader">ShaderCard (WebGL-шейдер)</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Интерактивные контролы</label>
                <select v-model="site.theme.microControls" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="rubber">RubberSegment + SlideCommit</option>
                  <option value="classic">Обычные кнопки</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Стиль кнопок</label>
                <select v-model="site.theme.buttonEffect" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="specular">SpecularButton (Блик по контуру)</option>
                  <option value="classic">Обычные кнопки</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Макет первого экрана</label>
                <select v-model="site.theme.heroLayout" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="centered">По центру</option>
                  <option value="split">Две колонки (Split)</option>
                  <option value="editorial">Журнальный (Editorial)</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Сетка преимуществ</label>
                <select v-model="site.theme.featuresLayout" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="cards">3 карточки</option>
                  <option value="bento">Bento-сетка</option>
                  <option value="list">Список со строками</option>
                </select>
              </div>
              <div>
                <label class="mb-1 block text-slate-400">Характер дизайна</label>
                <select v-model="site.theme.designStyle" class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white">
                  <option value="glass-dark">Стекло и свечение</option>
                  <option value="editorial-light">Журнальный (чистый)</option>
                  <option value="brutalist-grid">Брутализм (жёсткая сетка)</option>
                </select>
              </div>
            </div>
          </div>
        </div>

        <!-- Tab: AI Full Regenerate -->
        <div v-else class="flex-1 space-y-4 overflow-y-auto p-4 text-xs">
          <div class="rounded-xl border border-indigo-500/30 bg-indigo-500/10 p-3 text-indigo-200">
            Опишите, как должен выглядеть сайт, и ИИ пересоберёт все блоки и тексты.
          </div>
          <textarea
            v-model="fullAiPrompt"
            rows="4"
            placeholder="Например: Лендинг для школы английского языка с фокусом на разговорную практику..."
            class="w-full rounded-xl border border-slate-700 bg-slate-950 p-3 text-xs text-white outline-none focus:border-indigo-500"
          />
          <button
            @click="regenerateWholeSite"
            :disabled="aiLoading || !fullAiPrompt.trim()"
            class="flex w-full items-center justify-center gap-1.5 rounded-xl bg-indigo-600 py-2.5 font-semibold text-white hover:bg-indigo-500 disabled:opacity-50"
          >
            <Sparkles class="h-4 w-4" />
            {{ aiLoading ? 'Генерирую...' : 'Пересобрать с ИИ' }}
          </button>
        </div>
      </aside>

      <!-- Center Live Canvas -->
      <main class="flex-1 overflow-y-auto bg-[#060608] p-4 sm:p-8">
        <div
          class="mx-auto overflow-hidden rounded-2xl border border-white/[0.08] shadow-2xl transition-all"
          :class="viewport === 'mobile' ? 'max-w-[390px]' : 'max-w-6xl'"
        >
          <SiteBlockRenderer
            v-for="blk in site.blocks"
            :key="blk.id"
            :block="blk"
            :theme="site.theme"
            :editable="true"
            :selected="selectedBlockId === blk.id"
            @select="selectedBlockId = blk.id"
          />
        </div>
      </main>

      <!-- Right Inspector -->
      <aside class="w-80 shrink-0 overflow-y-auto border-l border-white/[0.08] bg-[#0c0d12]/80 p-4">
        <template v-if="selectedBlock">
          <div class="mb-4 flex items-center justify-between border-b border-slate-800 pb-3">
            <div>
              <div class="text-xs text-slate-400">Редактирование блока</div>
              <div class="font-bold text-white">{{ getBlockLabel(selectedBlock.type) }}</div>
            </div>
          </div>

          <!-- AI Rewrite for this block -->
          <div class="mb-5 rounded-xl border border-indigo-500/30 bg-indigo-950/30 p-3">
            <div class="mb-2 flex items-center gap-1.5 text-xs font-semibold text-indigo-300">
              <Wand2 class="h-3.5 w-3.5" />
              Улучшить блок с ИИ
            </div>
            <div class="flex gap-2">
              <input
                v-model="blockAiInstruction"
                type="text"
                placeholder="Сделай текст короче и ярче"
                class="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 text-xs text-white outline-none"
              />
              <button
                @click="rewriteSelectedBlock"
                :disabled="blockAiLoading || !blockAiInstruction.trim()"
                class="rounded-lg bg-indigo-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-indigo-500 disabled:opacity-50"
              >
                {{ blockAiLoading ? '...' : 'Ок' }}
              </button>
            </div>
          </div>

          <!-- Dynamic scalar fields -->
          <div class="space-y-3 text-xs">
            <template v-for="(val, key) in selectedBlock.data" :key="key">
              <div v-if="typeof val === 'string'">
                <label class="mb-1 block font-medium text-slate-400">{{ key }}</label>
                <textarea
                  v-if="val.length > 60"
                  v-model="selectedBlock.data[key]"
                  rows="3"
                  class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-indigo-500"
                />
                <input
                  v-else
                  v-model="selectedBlock.data[key]"
                  type="text"
                  class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-indigo-500"
                />
              </div>

              <!-- Array of strings (e.g. header/footer links) -->
              <div v-else-if="Array.isArray(val) && typeof val[0] === 'string'">
                <label class="mb-1 block font-medium text-slate-400">{{ key }}</label>
                <div class="space-y-1.5">
                  <input
                    v-for="(_, idx) in val"
                    :key="idx"
                    v-model="selectedBlock.data[key][idx]"
                    type="text"
                    class="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-1.5 text-white outline-none"
                  />
                </div>
              </div>

              <!-- Array of objects (items) -->
              <div v-else-if="Array.isArray(val)" class="space-y-3 pt-2">
                <div class="font-semibold text-slate-300">Элементы ({{ val.length }})</div>
                <div
                  v-for="(item, idx) in val"
                  :key="idx"
                  class="space-y-2 rounded-xl border border-slate-800 bg-slate-950/70 p-3"
                >
                  <div class="text-[11px] font-bold text-indigo-400">#{{ idx + 1 }}</div>
                  <template v-for="(ival, ikey) in item" :key="ikey">
                    <div v-if="typeof ival === 'string'">
                      <label class="mb-0.5 block text-[11px] text-slate-400">{{ ikey }}</label>
                      <input
                        v-model="item[ikey]"
                        type="text"
                        class="w-full rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs text-white outline-none"
                      />
                    </div>
                  </template>
                </div>
              </div>
            </template>
          </div>
        </template>
        <div v-else class="py-12 text-center text-xs text-slate-500">
          Кликните на любой блок на холсте, чтобы отредактировать его содержимое.
        </div>
      </aside>
    </div>

    <!-- Add Block Modal -->
    <div v-if="showBlockModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-4 backdrop-blur-md">
      <div class="max-h-[85vh] w-full max-w-3xl overflow-hidden rounded-2xl border border-white/[0.1] bg-[#0c0d12] shadow-2xl">
        <div class="flex items-center justify-between border-b border-white/[0.08] px-6 py-4">
          <h3 class="text-lg font-semibold text-white">Библиотека готовых блоков</h3>
          <button @click="showBlockModal = false" class="rounded-full border border-white/10 p-1.5 text-zinc-400 hover:text-white">
            <X class="h-4 w-4" />
          </button>
        </div>
        <div class="grid max-h-[70vh] gap-3 overflow-y-auto p-6 sm:grid-cols-2">
          <button
            v-for="preset in presets"
            :key="preset.type"
            @click="addBlockFromPreset(preset)"
            class="rounded-xl border border-white/[0.08] bg-white/[0.02] p-4 text-left transition hover:border-indigo-500/60 hover:bg-indigo-500/10"
          >
            <div class="font-mono-accent text-[11px] font-semibold uppercase tracking-wider text-indigo-400">{{ preset.category }}</div>
            <div class="mt-1 font-semibold text-white">{{ preset.label }}</div>
            <div class="mt-1 text-xs text-zinc-400">{{ preset.description }}</div>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
