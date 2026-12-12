<script setup lang="ts">
import { computed, ref } from 'vue'
import { ArrowLeft, ArrowRight, Check, Sparkles, Wand2 } from 'lucide-vue-next'
import RubberSegment from '@/components/effects/RubberSegment.vue'

export interface WizardPayload {
  prompt: string
  niche: string
  brand_name: string
  style: 'dark' | 'light'
  colors: {
    primaryColor: string
    bgColor: string
    surfaceColor: string
    textColor: string
    mutedColor: string
  }
  effects: {
    heroEffect: string
    textEffect: string
    cardEffect: string
    microControls: string
    buttonEffect: string
  }
  sections: string[]
  model?: string
}

defineProps<{
  loading?: boolean
}>()

const emit = defineEmits<{
  (e: 'generate', payload: WizardPayload): void
}>()

const step = ref(1)

const niches = [
  { id: 'SaaS / IT-сервис', label: 'SaaS / IT-сервис', desc: 'Сервисы, боты, платформы', hint: 'Облачный сервис для автоматизации работы команд и аналитики продаж', heroSample: 'Управляйте продажами в одном окне' },
  { id: 'Кофейня / Ресторан', label: 'Кофейня / Кафе', desc: 'Меню, столики, доставка', hint: 'Уютная кофейня с авторским кофе, завтраками и свежей выпечкой', heroSample: 'Свежая обжарка и выпечка к 8 утра' },
  { id: 'Дизайн-студия / Агентство', label: 'Студия / Агентство', desc: 'Кейсы, услуги, бриф', hint: 'Веб-студия полного цикла: брендинг, дизайн интерфейсов и разработка', heroSample: 'Сайты и бренды, которые приводят заявки' },
  { id: 'Онлайн-школа / Курсы', label: 'Онлайн-школа', desc: 'Программа, тарифы, запись', hint: 'Практический онлайн-курс с менторами, домашними заданиями и портфолио', heroSample: 'Освойте новую профессию за 12 недель' },
  { id: 'Красота / Медицина', label: 'Бьюти / Клиника', desc: 'Услуги, мастера, запись', hint: 'Современная студия красоты и ухода с онлайн-записью к мастерам', heroSample: 'Бережный уход и запись в два клика' },
  { id: 'Магазин / Бренд', label: 'Магазин / Бренд', desc: 'Каталог, хиты, доставка', hint: 'Локальный бренд одежды и аксессуаров с доставкой по всей России', heroSample: 'Новая коллекция из натуральных тканей' },
  { id: 'Свой вариант', label: '+ Свой вариант', desc: 'Любая другая сфера', hint: '', heroSample: 'Уникальный сайт для вашего бизнеса' },
]

const selectedNiche = ref(niches[0].id)
const customNiche = ref('')
const brandName = ref('')
const prompt = ref('')

const palettes = [
  {
    id: 'indigo-dark',
    name: 'Тёмный Индиго',
    vibe: 'Для IT и стартапов',
    style: 'dark' as const,
    colors: {
      primaryColor: '#6366f1',
      bgColor: '#090d16',
      surfaceColor: '#111827',
      textColor: '#f8fafc',
      mutedColor: '#94a3b8',
    },
  },
  {
    id: 'espresso-cream',
    name: 'Тёплая Бумага',
    vibe: 'Для кафе и студий',
    style: 'light' as const,
    colors: {
      primaryColor: '#c85a32',
      bgColor: '#F6F0E4',
      surfaceColor: '#FCF8F0',
      textColor: '#231A15',
      mutedColor: '#6b5b52',
    },
  },
  {
    id: 'concrete-cobalt',
    name: 'Бетон и Кобальт',
    vibe: 'Строгий минимализм',
    style: 'light' as const,
    colors: {
      primaryColor: '#1D4ED8',
      bgColor: '#EAE7DF',
      surfaceColor: '#F5F3EE',
      textColor: '#141413',
      mutedColor: '#57534e',
    },
  },
  {
    id: 'graphite-lime',
    name: 'Графит и Лайм',
    vibe: 'Энергия и спорт',
    style: 'dark' as const,
    colors: {
      primaryColor: '#84cc16',
      bgColor: '#0a0a0a',
      surfaceColor: '#171717',
      textColor: '#fafafa',
      mutedColor: '#a3a3a3',
    },
  },
  {
    id: 'emerald-pine',
    name: 'Хвоя и Песок',
    vibe: 'Школы и эко-бренды',
    style: 'dark' as const,
    colors: {
      primaryColor: '#10b981',
      bgColor: '#0B1B15',
      surfaceColor: '#122920',
      textColor: '#F1E9D6',
      mutedColor: '#a7f3d0',
    },
  },
]

const selectedPaletteId = ref(palettes[0].id)
const customPrimary = ref(palettes[0].colors.primaryColor)
const customBg = ref(palettes[0].colors.bgColor)

const currentPalette = computed(() => palettes.find((p) => p.id === selectedPaletteId.value) || palettes[0])
const currentNicheObj = computed(() => niches.find((n) => n.id === selectedNiche.value) || niches[0])

function selectPalette(p: (typeof palettes)[number]) {
  selectedPaletteId.value = p.id
  customPrimary.value = p.colors.primaryColor
  customBg.value = p.colors.bgColor
}

function selectNiche(n: (typeof niches)[number]) {
  selectedNiche.value = n.id
  if (n.id !== 'Свой вариант' && !prompt.value.trim()) {
    prompt.value = n.hint
  }
}

const heroEffect = ref('aurora')
const heroEffectOptions = [
  { value: 'aurora', label: 'Сияние' },
  { value: 'particles', label: 'Частицы' },
  { value: 'liquid-circles', label: 'Орбиты' },
  { value: 'none', label: 'Чистый фон' },
]

const cardEffect = ref('spotlight')
const cardEffectOptions = [
  { value: 'spotlight', label: 'Подсветка' },
  { value: 'shader', label: 'WebGL-шейдер' },
  { value: 'none', label: 'Обычные' },
]

const buttonEffect = ref('specular')
const buttonEffectOptions = [
  { value: 'specular', label: 'С бликом' },
  { value: 'classic', label: 'Обычные' },
]

const availableSections = [
  { id: 'stats', label: 'Цифры' },
  { id: 'features', label: 'Преимущества' },
  { id: 'gallery', label: 'Портфолио' },
  { id: 'liquid_showcase', label: 'Орбиты 3D' },
  { id: 'pricing', label: 'Тарифы' },
  { id: 'testimonials', label: 'Отзывы' },
  { id: 'faq', label: 'FAQ' },
  { id: 'contact', label: 'Заявка' },
]
const selectedSections = ref<string[]>(['stats', 'features', 'pricing', 'faq', 'contact'])

function toggleSection(id: string) {
  if (selectedSections.value.includes(id)) {
    selectedSections.value = selectedSections.value.filter((s) => s !== id)
  } else {
    selectedSections.value.push(id)
  }
}

const selectedModel = ref('gc/gemini-2.5-flash')
const modelOptions = [
  { value: 'gc/gemini-2.5-flash', label: 'Студия Flash (~10с)' },
  { value: 'am/nemotron-3-ultra-550b-a55b', label: 'Nemotron 550B (~60с)' },
]

function submitWizard() {
  const base = currentPalette.value
  const effectiveNiche =
    selectedNiche.value === 'Свой вариант'
      ? customNiche.value.trim() || 'Свой бизнес'
      : selectedNiche.value
  emit('generate', {
    prompt: prompt.value.trim() || currentNicheObj.value.hint || `Сайт для сферы: ${effectiveNiche}`,
    niche: effectiveNiche,
    brand_name: brandName.value.trim(),
    style: base.style,
    colors: {
      ...base.colors,
      primaryColor: customPrimary.value,
      bgColor: customBg.value,
    },
    effects: {
      heroEffect: heroEffect.value,
      textEffect: 'blur',
      cardEffect: cardEffect.value,
      microControls: 'rubber',
      buttonEffect: buttonEffect.value,
    },
    sections: selectedSections.value,
    model: selectedModel.value,
  })
}
</script>

<template>
  <div class="grid gap-8 lg:grid-cols-12">
    <!-- LEFT: CLEAR STEP-BY-STEP CONTROLS (7 cols) -->
    <div class="lg:col-span-7">
      <!-- Step Pills -->
      <div class="mb-6 flex flex-wrap items-center gap-2 border-b border-white/[0.08] pb-4">
        <button
          v-for="s in [1, 2, 3]"
          :key="s"
          type="button"
          @click="step = s"
          class="inline-flex items-center gap-1.5 rounded-full px-3.5 py-1.5 text-xs font-medium transition"
          :class="
            step === s
              ? 'bg-white text-zinc-950 font-semibold'
              : step > s
                ? 'bg-emerald-500/15 text-emerald-300'
                : 'border border-white/10 bg-white/[0.03] text-zinc-400 hover:text-white'
          "
        >
          <Check v-if="step > s" class="h-3 w-3" />
          <span>{{ s }}. {{ s === 1 ? 'О чём сайт' : s === 2 ? 'Цвета' : 'Эффекты и блоки' }}</span>
        </button>
      </div>

      <!-- STEP 1: NICHE & BRIEF -->
      <div v-if="step === 1" class="space-y-5">
        <div>
          <div class="mb-2.5 text-xs font-medium text-zinc-300">1. Выберите сферу бизнеса</div>
          <div class="grid grid-cols-2 gap-2.5 sm:grid-cols-3">
            <button
              v-for="n in niches"
              :key="n.id"
              type="button"
              @click="selectNiche(n)"
              class="rounded-xl border p-3 text-left transition"
              :class="[
                n.id === 'Свой вариант' ? 'col-span-2 sm:col-span-3 border-dashed' : '',
                selectedNiche === n.id
                  ? 'border-indigo-500 bg-indigo-500/15 text-white'
                  : 'border-white/[0.08] bg-white/[0.02] text-zinc-300 hover:border-white/20',
              ]"
            >
              <div class="text-xs font-semibold">{{ n.label }}</div>
              <div class="mt-0.5 text-[11px] text-zinc-400">{{ n.desc }}</div>
            </button>
          </div>

          <div v-if="selectedNiche === 'Свой вариант'" class="mt-3">
            <label class="mb-1.5 block text-xs font-medium text-indigo-300">Укажите вашу сферу бизнеса</label>
            <input
              v-model="customNiche"
              type="text"
              placeholder="Например: Автосервис, юридическая компания, фотостудия, доставка цветов..."
              class="w-full rounded-xl border border-indigo-500/40 bg-black/60 px-3.5 py-2.5 text-sm text-white placeholder-zinc-600 outline-none focus:border-indigo-400"
            />
          </div>
        </div>

        <div class="grid gap-3 sm:grid-cols-3">
          <div>
            <label class="mb-1.5 block text-xs font-medium text-zinc-300">Название проекта</label>
            <input
              v-model="brandName"
              type="text"
              placeholder="Например: Покровка 19"
              class="w-full rounded-xl border border-white/10 bg-black/50 px-3.5 py-2.5 text-sm text-white placeholder-zinc-600 outline-none focus:border-indigo-500"
            />
          </div>
          <div class="sm:col-span-2">
            <label class="mb-1.5 block text-xs font-medium text-zinc-300">Что предлагаете клиентам?</label>
            <input
              v-model="prompt"
              type="text"
              placeholder="Коротко опишите продукт, город или главную фишку..."
              class="w-full rounded-xl border border-white/10 bg-black/50 px-3.5 py-2.5 text-sm text-white placeholder-zinc-600 outline-none focus:border-indigo-500"
            />
          </div>
        </div>

        <div class="flex justify-end">
          <button
            type="button"
            @click="step = 2"
            class="inline-flex items-center gap-2 rounded-full bg-white px-6 py-2.5 text-xs font-semibold text-zinc-950 hover:bg-zinc-200"
          >
            Выбрать цвета
            <ArrowRight class="h-4 w-4" />
          </button>
        </div>
      </div>

      <!-- STEP 2: PALETTE & COLORS -->
      <div v-else-if="step === 2" class="space-y-5">
        <div>
          <div class="mb-2.5 text-xs font-medium text-zinc-300">2. Выберите готовую палитру или задайте свои цвета</div>
          <div class="grid gap-2.5 sm:grid-cols-3">
            <button
              v-for="p in palettes"
              :key="p.id"
              type="button"
              @click="selectPalette(p)"
              class="rounded-xl border p-3 text-left transition"
              :class="
                selectedPaletteId === p.id
                  ? 'border-indigo-500 bg-indigo-500/15'
                  : 'border-white/[0.08] bg-white/[0.02] hover:border-white/20'
              "
            >
              <div class="mb-2 flex items-center gap-1.5">
                <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.bgColor }" />
                <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.primaryColor }" />
                <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.textColor }" />
              </div>
              <div class="text-xs font-semibold text-white">{{ p.name }}</div>
              <div class="text-[11px] text-zinc-400">{{ p.vibe }}</div>
            </button>
          </div>
        </div>

        <div class="grid gap-3 sm:grid-cols-2">
          <label class="flex cursor-pointer items-center justify-between rounded-xl border border-white/[0.08] bg-black/40 px-4 py-2.5">
            <span class="text-xs text-zinc-300">Акцент (кнопки)</span>
            <div class="flex items-center gap-2">
              <input v-model="customPrimary" type="color" class="h-7 w-9 cursor-pointer rounded bg-transparent" />
              <span class="font-mono-accent text-xs text-zinc-400">{{ customPrimary }}</span>
            </div>
          </label>
          <label class="flex cursor-pointer items-center justify-between rounded-xl border border-white/[0.08] bg-black/40 px-4 py-2.5">
            <span class="text-xs text-zinc-300">Фон страницы</span>
            <div class="flex items-center gap-2">
              <input v-model="customBg" type="color" class="h-7 w-9 cursor-pointer rounded bg-transparent" />
              <span class="font-mono-accent text-xs text-zinc-400">{{ customBg }}</span>
            </div>
          </label>
        </div>

        <div class="flex items-center justify-between">
          <button
            type="button"
            @click="step = 1"
            class="inline-flex items-center gap-1.5 rounded-full border border-white/15 px-5 py-2.5 text-xs font-medium text-zinc-300 hover:bg-white/[0.05]"
          >
            <ArrowLeft class="h-3.5 w-3.5" /> Назад
          </button>
          <button
            type="button"
            @click="step = 3"
            class="inline-flex items-center gap-2 rounded-full bg-white px-6 py-2.5 text-xs font-semibold text-zinc-950 hover:bg-zinc-200"
          >
            Настроить эффекты
            <ArrowRight class="h-4 w-4" />
          </button>
        </div>
      </div>

      <!-- STEP 3: VUE BITS EFFECTS & SECTIONS -->
      <div v-else class="space-y-5">
        <div class="grid gap-4 sm:grid-cols-2">
          <div>
            <div class="mb-1.5 text-xs font-medium text-zinc-300">Атмосфера первого экрана</div>
            <RubberSegment v-model="heroEffect" :options="heroEffectOptions" accent-color="#6366f1" size="sm" />
          </div>
          <div>
            <div class="mb-1.5 text-xs font-medium text-zinc-300">Подсветка карточек</div>
            <RubberSegment v-model="cardEffect" :options="cardEffectOptions" accent-color="#6366f1" size="sm" />
          </div>
        </div>

        <div class="grid gap-4 sm:grid-cols-2">
          <div>
            <div class="mb-1.5 text-xs font-medium text-zinc-300">Стиль кнопок</div>
            <RubberSegment v-model="buttonEffect" :options="buttonEffectOptions" accent-color="#6366f1" size="sm" />
          </div>
          <div>
            <div class="mb-1.5 text-xs font-medium text-zinc-300">Модель ИИ</div>
            <RubberSegment v-model="selectedModel" :options="modelOptions" accent-color="#6366f1" size="sm" />
          </div>
        </div>

        <div>
          <div class="mb-2 text-xs font-medium text-zinc-300">Блоки на странице</div>
          <div class="flex flex-wrap gap-2">
            <button
              v-for="sec in availableSections"
              :key="sec.id"
              type="button"
              @click="toggleSection(sec.id)"
              class="inline-flex items-center gap-1.5 rounded-full border px-3 py-1.5 text-xs font-medium transition"
              :class="
                selectedSections.includes(sec.id)
                  ? 'border-indigo-500 bg-indigo-500/20 text-indigo-200'
                  : 'border-white/10 bg-white/[0.02] text-zinc-400 hover:border-white/20'
              "
            >
              <Sparkles v-if="sec.id === 'liquid_showcase'" class="h-3 w-3 text-indigo-400" />
              <span>{{ sec.label }}</span>
            </button>
          </div>
        </div>

        <div class="flex items-center justify-between pt-1">
          <button
            type="button"
            @click="step = 2"
            class="inline-flex items-center gap-1.5 rounded-full border border-white/15 px-5 py-2.5 text-xs font-medium text-zinc-300 hover:bg-white/[0.05]"
          >
            <ArrowLeft class="h-3.5 w-3.5" /> Назад
          </button>
          <button
            type="button"
            :disabled="loading"
            @click="submitWizard"
            class="inline-flex items-center gap-2 rounded-full bg-white px-7 py-3 text-sm font-semibold text-zinc-950 shadow-[0_0_30px_rgba(255,255,255,0.16)] transition hover:bg-zinc-200 disabled:opacity-50"
          >
            <Wand2 class="h-4 w-4" />
            {{ loading ? 'ИИ собирает сайт...' : 'Сгенерировать сайт' }}
          </button>
        </div>
      </div>
    </div>

    <!-- RIGHT: LIVE VISUAL MINI-PREVIEW (5 cols) -->
    <div class="lg:col-span-5">
      <div class="mb-2 flex items-center justify-between text-[11px] text-zinc-400">
        <span class="font-mono-accent uppercase tracking-wider">Предпросмотр макета</span>
        <span>{{ currentPalette.name }} • {{ selectedSections.length }} блоков</span>
      </div>

      <div
        class="relative overflow-hidden rounded-2xl border border-white/15 p-5 transition-colors duration-300"
        :style="{ backgroundColor: customBg, color: currentPalette.colors.textColor }"
      >
        <!-- Simulated Hero Effect Glow -->
        <div
          v-if="heroEffect !== 'none'"
          class="pointer-events-none absolute -right-10 -top-10 h-44 w-44 rounded-full opacity-30 blur-3xl transition-all"
          :style="{ backgroundColor: customPrimary }"
        />

        <!-- Mini Header -->
        <div class="relative z-10 flex items-center justify-between border-b border-current/10 pb-3 text-xs">
          <span class="font-bold">{{ brandName.trim() || currentNicheObj.label }}</span>
          <span
            class="rounded-full px-3 py-1 text-[10px] font-semibold text-white"
            :style="{ backgroundColor: customPrimary }"
          >
            Заявка
          </span>
        </div>

        <!-- Mini Hero -->
        <div class="relative z-10 py-6 text-center">
          <div class="text-lg font-bold leading-snug">
            {{ currentNicheObj.heroSample }}
          </div>
          <p class="mx-auto mt-2 max-w-xs text-[11px] opacity-75">
            {{ (prompt.trim() || currentNicheObj.hint).slice(0, 88) }}
          </p>
          <div class="mt-4 flex justify-center gap-2">
            <span
              class="rounded-full px-4 py-1.5 text-[11px] font-semibold text-white"
              :style="{
                backgroundColor: customPrimary,
                boxShadow: buttonEffect === 'specular' ? `0 0 18px ${customPrimary}88` : 'none',
              }"
            >
              Начать
            </span>
            <span class="rounded-full border border-current/20 px-4 py-1.5 text-[11px] opacity-80">
              Подробнее
            </span>
          </div>
        </div>

        <!-- Mini Cards Preview -->
        <div class="relative z-10 grid grid-cols-3 gap-2">
          <div
            v-for="idx in 3"
            :key="idx"
            class="rounded-xl p-2.5 text-[10px]"
            :style="{
              backgroundColor: currentPalette.colors.surfaceColor,
              border: cardEffect === 'shader' ? `1px solid ${customPrimary}66` : '1px solid rgba(255,255,255,0.06)',
            }"
          >
            <div class="mb-1.5 h-2 w-2 rounded-full" :style="{ backgroundColor: customPrimary }" />
            <div class="font-semibold opacity-90">Блок {{ idx }}</div>
            <div class="mt-0.5 opacity-60">Адаптивно</div>
          </div>
        </div>

        <!-- Mini Section Pills -->
        <div class="relative z-10 mt-4 flex flex-wrap gap-1 border-t border-current/10 pt-3">
          <span
            v-for="secId in selectedSections"
            :key="secId"
            class="rounded bg-current/10 px-2 py-0.5 text-[9px] font-medium opacity-80"
          >
            {{ availableSections.find((s) => s.id === secId)?.label }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
