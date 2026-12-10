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
}

defineProps<{
  loading?: boolean
}>()

const emit = defineEmits<{
  (e: 'generate', payload: WizardPayload): void
}>()

const step = ref(1)

const niches = [
  { id: 'SaaS / IT-сервис', label: 'SaaS / IT', hint: 'Облачный сервис для автоматизации работы команд и аналитики продаж' },
  { id: 'Кофейня / Ресторан', label: 'Кофейня / Кафе', hint: 'Уютная кофейня с авторским кофе, завтраками и свежей выпечкой' },
  { id: 'Дизайн-студия / Агентство', label: 'Студия / Агентство', hint: 'Веб-студия полного цикла: брендинг, дизайн интерфейсов и разработка' },
  { id: 'Онлайн-школа / Курсы', label: 'Онлайн-школа', hint: 'Практический онлайн-курс с менторами, домашними заданиями и портфолио' },
  { id: 'Красота / Медицина', label: 'Бьюти / Клиника', hint: 'Современная студия красоты и ухода с онлайн-записью к мастерам' },
  { id: 'Магазин / Бренд', label: 'Бренд / Магазин', hint: 'Локальный бренд одежды и аксессуаров с доставкой по всей России' },
  { id: 'Архитектура / Недвижимость', label: 'Архитектура', hint: 'Бюро частной архитектуры и минималистичных интерьеров под ключ' },
  { id: 'Услуги для бизнеса', label: 'Другая ниша', hint: 'Консалтинг, маркетинг или локальный сервис с быстрой заявкой' },
]

const selectedNiche = ref(niches[0].id)
const brandName = ref('')
const prompt = ref('')

const palettes = [
  {
    id: 'indigo-dark',
    name: 'Тёмный Индиго',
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
    name: 'Эспрессо и Бумага',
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

function selectPalette(p: (typeof palettes)[number]) {
  selectedPaletteId.value = p.id
  customPrimary.value = p.colors.primaryColor
  customBg.value = p.colors.bgColor
}

function selectNiche(n: (typeof niches)[number]) {
  selectedNiche.value = n.id
  if (!prompt.value.trim()) {
    prompt.value = n.hint
  }
}

const heroEffect = ref('aurora')
const heroEffectOptions = [
  { value: 'aurora', label: 'Aurora' },
  { value: 'particles', label: 'Particles' },
  { value: 'liquid-circles', label: 'Liquid Circles' },
  { value: 'none', label: 'Без фона' },
]

const cardEffect = ref('spotlight')
const cardEffectOptions = [
  { value: 'spotlight', label: 'Spotlight' },
  { value: 'shader', label: 'ShaderCard' },
  { value: 'none', label: 'Обычные' },
]

const buttonEffect = ref('specular')
const buttonEffectOptions = [
  { value: 'specular', label: 'Specular' },
  { value: 'classic', label: 'Обычные' },
]

const availableSections = [
  { id: 'stats', label: 'Цифры и факты' },
  { id: 'features', label: 'Преимущества / Услуги' },
  { id: 'gallery', label: 'Портфолио / Витрина' },
  { id: 'liquid_showcase', label: 'Орбиты Liquid Circles' },
  { id: 'pricing', label: 'Тарифы и цены' },
  { id: 'testimonials', label: 'Отзывы' },
  { id: 'faq', label: 'FAQ' },
  { id: 'contact', label: 'Форма заявки' },
]
const selectedSections = ref<string[]>(['stats', 'features', 'pricing', 'faq', 'contact'])

function toggleSection(id: string) {
  if (selectedSections.value.includes(id)) {
    selectedSections.value = selectedSections.value.filter((s) => s !== id)
  } else {
    selectedSections.value.push(id)
  }
}

function submitWizard() {
  const base = currentPalette.value
  emit('generate', {
    prompt: prompt.value.trim() || niches.find((n) => n.id === selectedNiche.value)?.hint || 'Современный сайт',
    niche: selectedNiche.value,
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
  })
}
</script>

<template>
  <div>
    <!-- Step Progress Header -->
    <div class="mb-6 flex flex-wrap items-center justify-between gap-3 border-b border-white/[0.08] pb-4">
      <div class="flex items-center gap-2">
        <span
          v-for="s in [1, 2, 3]"
          :key="s"
          @click="step = s"
          class="font-mono-accent inline-flex cursor-pointer items-center gap-1.5 rounded-full px-3 py-1 text-xs font-medium transition"
          :class="
            step === s
              ? 'bg-indigo-600 text-white'
              : step > s
                ? 'bg-emerald-500/15 text-emerald-300'
                : 'border border-white/10 bg-white/[0.03] text-zinc-400'
          "
        >
          <Check v-if="step > s" class="h-3 w-3" />
          <span>{{ s }}. {{ s === 1 ? 'Тематика' : s === 2 ? 'Цвета' : 'Эффекты и блоки' }}</span>
        </span>
      </div>
      <span class="font-mono-accent text-[11px] text-zinc-500">Адаптивно под 375px / 768px / 1440px</span>
    </div>

    <!-- STEP 1: NICHE & BRIEF -->
    <div v-if="step === 1" class="space-y-5">
      <div>
        <label class="font-mono-accent mb-2.5 block text-[11px] uppercase tracking-wider text-zinc-400">
          Выберите тематику проекта
        </label>
        <div class="grid grid-cols-2 gap-2.5 sm:grid-cols-4">
          <button
            v-for="n in niches"
            :key="n.id"
            type="button"
            @click="selectNiche(n)"
            class="rounded-xl border px-3 py-2.5 text-left text-xs font-medium transition"
            :class="
              selectedNiche === n.id
                ? 'border-indigo-500 bg-indigo-500/15 text-white'
                : 'border-white/[0.08] bg-white/[0.02] text-zinc-300 hover:border-white/20'
            "
          >
            {{ n.label }}
          </button>
        </div>
      </div>

      <div class="grid gap-4 sm:grid-cols-3">
        <div>
          <label class="font-mono-accent mb-1.5 block text-[11px] uppercase tracking-wider text-zinc-400">
            Название бренда (необязательно)
          </label>
          <input
            v-model="brandName"
            type="text"
            placeholder="Например: Покровка 19"
            class="w-full rounded-xl border border-white/10 bg-black/50 px-4 py-2.5 text-sm text-white placeholder-zinc-600 outline-none focus:border-indigo-500"
          />
        </div>
        <div class="sm:col-span-2">
          <label class="font-mono-accent mb-1.5 block text-[11px] uppercase tracking-wider text-zinc-400">
            Опишите задачу и аудиторию
          </label>
          <input
            v-model="prompt"
            type="text"
            placeholder="Например: Спешелти кофейня в центре Москвы с завтраками и доставкой зерна..."
            class="w-full rounded-xl border border-white/10 bg-black/50 px-4 py-2.5 text-sm text-white placeholder-zinc-600 outline-none focus:border-indigo-500"
          />
        </div>
      </div>

      <div class="flex justify-end">
        <button
          type="button"
          @click="step = 2"
          class="inline-flex items-center gap-2 rounded-full bg-white px-6 py-2.5 text-xs font-semibold text-zinc-950 hover:bg-zinc-200"
        >
          Далее: выбор цветов
          <ArrowRight class="h-4 w-4" />
        </button>
      </div>
    </div>

    <!-- STEP 2: PALETTE & COLORS -->
    <div v-else-if="step === 2" class="space-y-5">
      <div>
        <label class="font-mono-accent mb-2.5 block text-[11px] uppercase tracking-wider text-zinc-400">
          Подберите палитру сайта
        </label>
        <div class="grid gap-3 sm:grid-cols-3 lg:grid-cols-5">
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
            <div class="mb-2.5 flex items-center gap-1.5">
              <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.bgColor }" />
              <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.primaryColor }" />
              <span class="h-5 w-5 rounded-full border border-white/20" :style="{ backgroundColor: p.colors.textColor }" />
            </div>
            <div class="text-xs font-semibold text-white">{{ p.name }}</div>
            <div class="font-mono-accent text-[10px] text-zinc-400">{{ p.style === 'dark' ? 'Тёмная' : 'Светлая' }}</div>
          </button>
        </div>
      </div>

      <div class="grid gap-4 sm:grid-cols-2">
        <div class="flex items-center justify-between rounded-xl border border-white/[0.08] bg-black/40 px-4 py-2.5">
          <span class="text-xs text-zinc-300">Свой акцентный цвет</span>
          <div class="flex items-center gap-2">
            <input v-model="customPrimary" type="color" class="h-7 w-9 cursor-pointer rounded bg-transparent" />
            <span class="font-mono-accent text-xs text-zinc-400">{{ customPrimary }}</span>
          </div>
        </div>
        <div class="flex items-center justify-between rounded-xl border border-white/[0.08] bg-black/40 px-4 py-2.5">
          <span class="text-xs text-zinc-300">Свой цвет фона</span>
          <div class="flex items-center gap-2">
            <input v-model="customBg" type="color" class="h-7 w-9 cursor-pointer rounded bg-transparent" />
            <span class="font-mono-accent text-xs text-zinc-400">{{ customBg }}</span>
          </div>
        </div>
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
          Далее: эффекты Vue Bits
          <ArrowRight class="h-4 w-4" />
        </button>
      </div>
    </div>

    <!-- STEP 3: VUE BITS EFFECTS & SECTIONS -->
    <div v-else class="space-y-5">
      <div class="grid gap-4 md:grid-cols-3">
        <div>
          <label class="font-mono-accent mb-2 block text-[11px] uppercase tracking-wider text-zinc-400">Фон Hero</label>
          <RubberSegment v-model="heroEffect" :options="heroEffectOptions" accent-color="#6366f1" size="sm" />
        </div>
        <div>
          <label class="font-mono-accent mb-2 block text-[11px] uppercase tracking-wider text-zinc-400">Карточки</label>
          <RubberSegment v-model="cardEffect" :options="cardEffectOptions" accent-color="#6366f1" size="sm" />
        </div>
        <div>
          <label class="font-mono-accent mb-2 block text-[11px] uppercase tracking-wider text-zinc-400">Кнопки</label>
          <RubberSegment v-model="buttonEffect" :options="buttonEffectOptions" accent-color="#6366f1" size="sm" />
        </div>
      </div>

      <div>
        <label class="font-mono-accent mb-2 block text-[11px] uppercase tracking-wider text-zinc-400">
          Какие блоки включить на страницу
        </label>
        <div class="flex flex-wrap gap-2">
          <button
            v-for="sec in availableSections"
            :key="sec.id"
            type="button"
            @click="toggleSection(sec.id)"
            class="inline-flex items-center gap-1.5 rounded-full border px-3.5 py-1.5 text-xs font-medium transition"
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

      <div class="flex items-center justify-between pt-2">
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
          {{ loading ? 'ИИ собирает сайт...' : 'Сгенерировать сайт с ИИ' }}
        </button>
      </div>
    </div>
  </div>
</template>
