<script setup lang="ts">
import { ref } from 'vue'
import { Check, ChevronDown, Mail, MapPin, Phone, Sparkles } from 'lucide-vue-next'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import ParticlesCanvas from '@/components/effects/ParticlesCanvas.vue'
import BlurText from '@/components/effects/BlurText.vue'
import ShinyText from '@/components/effects/ShinyText.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import ShaderCard from '@/components/effects/ShaderCard.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import SlideCommit from '@/components/effects/SlideCommit.vue'
import SpecularButton from '@/components/effects/SpecularButton.vue'
import LiquidCircles from '@/components/effects/LiquidCircles.vue'
import type { SiteBlock, SiteTheme } from '@/types/site'

const props = defineProps<{
  block: SiteBlock
  theme: SiteTheme
  editable?: boolean
  selected?: boolean
}>()

const emit = defineEmits<{
  (e: 'select'): void
}>()

function onPublicCtaClick() {
  if (props.editable) return
  const target = document.getElementById('sf-contact') || document.getElementById('sf-pricing')
  if (target) {
    target.scrollIntoView({ behavior: 'smooth' })
  }
}

const openFaqIndex = ref<number | null>(0)
const contactSubmitted = ref(false)
const billingCycle = ref<'monthly' | 'yearly'>('monthly')
const billingOptions = [
  { value: 'monthly', label: 'Помесячно' },
  { value: 'yearly', label: 'На год (−20%)' },
]

function formatPlanPrice(rawPrice: string) {
  if (billingCycle.value !== 'yearly') return rawPrice
  const digits = rawPrice.replace(/[^\d]/g, '')
  const num = Number(digits)
  if (!num || num <= 0) return rawPrice
  const discounted = Math.round((num * 0.8) / 10) * 10
  return `${discounted.toLocaleString('ru-RU')} ₽`
}

async function handleCtaCommit() {
  await new Promise((r) => setTimeout(r, 500))
}

function toggleFaq(idx: number) {
  openFaqIndex.value = openFaqIndex.value === idx ? null : idx
}

function submitDemoForm() {
  contactSubmitted.value = true
  setTimeout(() => {
    contactSubmitted.value = false
  }, 3000)
}
</script>

<template>
  <div
    @click="editable ? emit('select') : undefined"
    class="relative overflow-x-hidden transition-all"
    :class="[
      editable ? 'cursor-pointer hover:outline hover:outline-2 hover:outline-indigo-400/70' : '',
      selected ? 'outline outline-2 outline-indigo-500 ring-4 ring-indigo-500/20' : '',
    ]"
    :style="{
      backgroundColor: theme.bgColor,
      color: theme.textColor,
      fontFamily: theme.fontFamily,
    }"
  >
    <!-- HEADER -->
    <header
      v-if="block.type === 'header'"
      class="border-b px-4 py-3.5 sm:px-6 sm:py-4"
      :style="{ borderColor: theme.surfaceColor }"
    >
      <div class="mx-auto flex max-w-6xl items-center justify-between gap-3">
        <div class="min-w-0 truncate text-base font-bold tracking-tight sm:text-xl">{{ block.data.brand }}</div>
        <nav class="hidden items-center gap-6 text-sm md:flex" :style="{ color: theme.mutedColor }">
          <span v-for="(link, i) in block.data.links || []" :key="i" class="cursor-pointer hover:opacity-80">
            {{ link }}
          </span>
        </nav>
        <button
          type="button"
          @click="onPublicCtaClick"
          class="shrink-0 px-3.5 py-2 text-xs font-semibold text-white transition hover:opacity-90 sm:px-4 sm:text-sm"
          :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
        >
          {{ block.data.ctaText }}
        </button>
      </div>
    </header>

    <!-- HERO -->
    <section v-else-if="block.type === 'hero'" class="relative overflow-hidden px-4 py-12 sm:px-6 sm:py-20 md:py-28">
      <AuroraBackground
        v-if="theme.heroEffect === 'aurora' || theme.heroEffect === 'aurora-particles'"
        :primary-color="theme.primaryColor"
      />
      <ParticlesCanvas
        v-if="theme.heroEffect === 'particles' || theme.heroEffect === 'aurora-particles'"
        :color="theme.primaryColor"
        :count="36"
      />
      <div
        v-if="theme.heroEffect === 'liquid-circles'"
        class="pointer-events-none absolute inset-0 opacity-60"
      >
        <LiquidCircles :accent-color="theme.primaryColor" :interactive="false" :background-mode="true" />
      </div>

      <!-- SPLIT HERO LAYOUT -->
      <div
        v-if="theme.heroLayout === 'split'"
        class="relative z-10 mx-auto grid max-w-6xl items-center gap-8 md:grid-cols-12 md:gap-10"
      >
        <div class="md:col-span-7">
          <div
            v-if="block.data.badge"
            class="mb-4 inline-flex items-center gap-2 px-3.5 py-1 text-xs font-semibold uppercase tracking-wider"
            :style="{ backgroundColor: theme.surfaceColor, color: theme.primaryColor, borderRadius: '999px' }"
          >
            <Sparkles class="h-3.5 w-3.5" />
            <span>{{ block.data.badge }}</span>
          </div>
          <h1 class="text-3xl font-extrabold leading-[1.1] tracking-tight sm:text-5xl">
            <BlurText v-if="theme.textEffect !== 'none'" :text="String(block.data.title || '')" />
            <span v-else>{{ block.data.title }}</span>
          </h1>
          <p class="mt-4 max-w-xl text-base leading-relaxed sm:mt-5 sm:text-lg" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
          <div class="mt-7 flex flex-col gap-3 sm:flex-row sm:flex-wrap sm:items-center">
            <SpecularButton
              v-if="theme.buttonEffect !== 'classic'"
              :accent-color="theme.primaryColor"
              variant="solid"
              :border-radius="theme.borderRadius"
              class="w-full sm:w-auto"
              @click="onPublicCtaClick"
            >
              {{ block.data.primaryCta }}
            </SpecularButton>
            <button
              v-else
              type="button"
              @click="onPublicCtaClick"
              class="w-full px-6 py-3 text-sm font-semibold text-white shadow-lg transition hover:opacity-90 sm:w-auto sm:text-base"
              :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
            >
              {{ block.data.primaryCta }}
            </button>
            <button
              v-if="block.data.secondaryCta"
              type="button"
              @click="onPublicCtaClick"
              class="w-full border px-6 py-3 text-sm font-semibold transition hover:opacity-80 sm:w-auto sm:text-base"
              :style="{ borderColor: theme.mutedColor + '55', backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
            >
              {{ block.data.secondaryCta }}
            </button>
          </div>
        </div>
        <div
          class="p-6 sm:p-8 md:col-span-5"
          :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius, border: `1px solid ${theme.primaryColor}33` }"
        >
          <img
            v-if="block.data.image"
            :src="block.data.image"
            alt=""
            class="mb-4 h-48 w-full object-cover"
            :style="{ borderRadius: theme.borderRadius }"
          />
          <div class="text-xs font-semibold uppercase tracking-wider" :style="{ color: theme.primaryColor }">
            {{ block.data.highlight || 'Актуально' }}
          </div>
          <div class="mt-4 space-y-2.5">
            <div
              v-for="(it, idx) in (block.data.items || [{ label: 'Запуск', value: 'от 3 дней' }, { label: 'Поддержка', value: '24/7' }])"
              :key="idx"
              class="flex items-center justify-between px-4 py-3 text-xs sm:text-sm"
              :style="{ backgroundColor: theme.bgColor, borderRadius: theme.borderRadius }"
            >
              <span :style="{ color: theme.mutedColor }">{{ it.label }}</span>
              <span class="font-bold" :style="{ color: theme.primaryColor }">{{ it.value }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- EDITORIAL HERO LAYOUT -->
      <div
        v-else-if="theme.heroLayout === 'editorial'"
        class="relative z-10 mx-auto max-w-6xl"
      >
        <div class="border-b pb-4 text-xs uppercase tracking-widest" :style="{ borderColor: theme.surfaceColor, color: theme.mutedColor }">
          {{ block.data.badge || 'Проект' }}
        </div>
        <h1 class="mt-6 max-w-4xl text-3xl font-extrabold leading-[1.06] tracking-tight sm:text-5xl md:text-6xl">
          <BlurText v-if="theme.textEffect !== 'none'" :text="String(block.data.title || '')" />
          <span v-else>{{ block.data.title }}</span>
        </h1>
        <div class="mt-6 grid items-end gap-6 md:grid-cols-12">
          <p class="text-base leading-relaxed sm:text-lg md:col-span-7" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
          <div class="flex flex-col gap-3 sm:flex-row md:col-span-5 md:justify-end">
            <button
              type="button"
              @click="onPublicCtaClick"
              class="w-full px-6 py-3.5 text-sm font-semibold text-white transition hover:opacity-90 sm:w-auto"
              :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
            >
              {{ block.data.primaryCta }}
            </button>
          </div>
        </div>
        <div v-if="block.data.image" class="mt-8 overflow-hidden" :style="{ borderRadius: theme.borderRadius }">
          <img :src="block.data.image" alt="" class="h-64 w-full object-cover sm:h-80 md:h-96" />
        </div>
      </div>

      <!-- CENTERED HERO LAYOUT (DEFAULT) -->
      <div v-else class="relative z-10 mx-auto max-w-4xl text-center">
        <div
          v-if="block.data.badge"
          class="mb-5 inline-flex items-center gap-2 px-3.5 py-1.5 text-xs font-semibold uppercase tracking-wider"
          :style="{
            backgroundColor: theme.surfaceColor,
            color: theme.primaryColor,
            borderRadius: '999px',
          }"
        >
          <Sparkles class="h-3.5 w-3.5" />
          <ShinyText v-if="theme.textEffect !== 'none'" :text="block.data.badge" />
          <span v-else>{{ block.data.badge }}</span>
        </div>
        <h1 class="text-3xl font-extrabold leading-[1.1] tracking-tight sm:text-5xl md:text-6xl">
          <BlurText v-if="theme.textEffect !== 'none'" :text="String(block.data.title || '')" />
          <span v-else>{{ block.data.title }}</span>
        </h1>
        <p class="mx-auto mt-4 max-w-2xl text-base leading-relaxed sm:mt-6 sm:text-xl" :style="{ color: theme.mutedColor }">
          {{ block.data.subtitle }}
        </p>
        <div class="mt-8 flex flex-col items-stretch justify-center gap-3 sm:mt-10 sm:flex-row sm:flex-wrap sm:items-center sm:gap-4">
          <SpecularButton
            v-if="theme.buttonEffect !== 'classic'"
            :accent-color="theme.primaryColor"
            variant="solid"
            :border-radius="theme.borderRadius"
            class="w-full sm:w-auto"
            @click="onPublicCtaClick"
          >
            {{ block.data.primaryCta }}
          </SpecularButton>
          <button
            v-else
            type="button"
            @click="onPublicCtaClick"
            class="w-full px-7 py-3.5 text-sm font-semibold text-white shadow-lg transition hover:opacity-90 sm:w-auto sm:text-base"
            :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
          >
            {{ block.data.primaryCta }}
          </button>
          <SpecularButton
            v-if="block.data.secondaryCta && theme.buttonEffect !== 'classic'"
            :accent-color="theme.primaryColor"
            variant="glass"
            :border-radius="theme.borderRadius"
            class="w-full sm:w-auto"
            @click="onPublicCtaClick"
          >
            {{ block.data.secondaryCta }}
          </SpecularButton>
          <button
            v-else-if="block.data.secondaryCta"
            type="button"
            @click="onPublicCtaClick"
            class="w-full border px-7 py-3.5 text-sm font-semibold transition hover:opacity-80 sm:w-auto sm:text-base"
            :style="{
              borderColor: theme.mutedColor + '55',
              backgroundColor: theme.surfaceColor,
              borderRadius: theme.borderRadius,
            }"
          >
            {{ block.data.secondaryCta }}
          </button>
        </div>
        <p v-if="block.data.highlight" class="mt-5 text-xs sm:mt-6 sm:text-sm" :style="{ color: theme.mutedColor }">
          {{ block.data.highlight }}
        </p>
      </div>
    </section>

    <!-- STATS -->
    <section v-else-if="block.type === 'stats'" class="px-4 py-10 sm:px-6 sm:py-14">
      <div class="mx-auto max-w-6xl">
        <h2 v-if="block.data.title" class="mb-6 text-center text-xl font-bold sm:mb-8 sm:text-2xl">{{ block.data.title }}</h2>
        <div class="grid grid-cols-2 gap-3 sm:gap-4 md:grid-cols-4">
          <div
            v-for="(item, i) in block.data.items || []"
            :key="i"
            class="p-4 text-center sm:p-6"
            :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
          >
            <div class="text-2xl font-extrabold sm:text-3xl" :style="{ color: theme.primaryColor }">{{ item.value }}</div>
            <div class="mt-1 text-xs sm:text-sm" :style="{ color: theme.mutedColor }">{{ item.label }}</div>
          </div>
        </div>
      </div>
    </section>

    <!-- FEATURES -->
    <section v-else-if="block.type === 'features'" class="px-4 py-10 sm:px-6 sm:py-16">
      <div class="mx-auto max-w-6xl">
        <div class="mb-8 text-center sm:mb-12">
          <h2 class="text-2xl font-bold sm:text-3xl md:text-4xl">{{ block.data.title }}</h2>
          <p v-if="block.data.subtitle" class="mt-2.5 text-sm sm:mt-3 sm:text-base" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
        </div>

        <!-- LIST LAYOUT -->
        <div v-if="theme.featuresLayout === 'list'" class="mx-auto max-w-4xl divide-y" :style="{ borderColor: theme.surfaceColor }">
          <div
            v-for="(item, i) in block.data.items || []"
            :key="i"
            class="flex flex-col gap-2 py-5 sm:flex-row sm:items-center sm:justify-between sm:gap-6"
            :style="{ borderColor: theme.surfaceColor }"
          >
            <div class="flex items-center gap-3">
              <span class="text-xs font-bold" :style="{ color: theme.primaryColor }">0{{ i + 1 }}</span>
              <h3 class="text-base font-bold sm:text-lg">{{ item.title }}</h3>
            </div>
            <p class="text-sm sm:max-w-md sm:text-right" :style="{ color: theme.mutedColor }">{{ item.description }}</p>
          </div>
        </div>

        <!-- CARDS / BENTO LAYOUT -->
        <div v-else class="grid gap-4 sm:gap-6 md:grid-cols-3">
          <component
            :is="theme.cardEffect === 'shader' ? ShaderCard : SpotlightCard"
            v-for="(item, i) in block.data.items || []"
            :key="i"
            :enabled="theme.cardEffect !== 'none'"
            :primary-color="theme.primaryColor"
            :spotlight-color="`${theme.primaryColor}33`"
            class="p-5 sm:p-6"
            :class="theme.featuresLayout === 'bento' && i === 0 ? 'md:col-span-2' : ''"
            :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
          >
            <div
              class="mb-4 flex h-10 w-10 items-center justify-center rounded-xl text-sm font-bold text-white"
              :style="{ backgroundColor: theme.primaryColor }"
            >
              0{{ i + 1 }}
            </div>
            <h3 class="text-lg font-bold">{{ item.title }}</h3>
            <p class="mt-2 text-sm leading-relaxed" :style="{ color: theme.mutedColor }">
              {{ item.description }}
            </p>
          </component>
        </div>
      </div>
    </section>

    <!-- GALLERY -->
    <section v-else-if="block.type === 'gallery'" class="px-6 py-16">
      <div class="mx-auto max-w-6xl">
        <div class="mb-12 text-center">
          <h2 class="text-3xl font-bold md:text-4xl">{{ block.data.title }}</h2>
          <p v-if="block.data.subtitle" class="mt-3 text-base" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
        </div>
        <div class="grid gap-6 md:grid-cols-3">
          <div
            v-for="(item, i) in block.data.items || []"
            :key="i"
            class="overflow-hidden p-6"
            :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
          >
            <div
              class="relative mb-4 flex h-44 items-end overflow-hidden p-4"
              :style="{
                background: `linear-gradient(135deg, ${theme.primaryColor}33, ${theme.primaryColor}88)`,
                borderRadius: theme.borderRadius,
              }"
            >
              <img
                v-if="item.image"
                :src="item.image"
                alt=""
                class="absolute inset-0 h-full w-full object-cover"
              />
              <span class="relative z-10 rounded-full bg-black/60 px-3 py-1 text-xs font-semibold text-white backdrop-blur">
                {{ item.tag }}
              </span>
            </div>
            <h3 class="text-lg font-bold">{{ item.title }}</h3>
            <p class="mt-2 text-sm" :style="{ color: theme.mutedColor }">{{ item.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- PRICING -->
    <section id="sf-pricing" v-else-if="block.type === 'pricing'" class="px-6 py-16">
      <div class="mx-auto max-w-6xl">
        <div class="mb-12 text-center">
          <h2 class="text-3xl font-bold md:text-4xl">{{ block.data.title }}</h2>
          <p v-if="block.data.subtitle" class="mt-3 text-base" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
          <div v-if="theme.microControls !== 'classic'" class="mt-6 flex justify-center">
            <RubberSegment
              v-model="billingCycle"
              :options="billingOptions"
              :accent-color="theme.primaryColor"
            />
          </div>
        </div>
        <div class="grid gap-6 md:grid-cols-3">
          <div
            v-for="(plan, i) in block.data.items || []"
            :key="i"
            class="flex flex-col justify-between p-7"
            :style="{
              backgroundColor: theme.surfaceColor,
              borderRadius: theme.borderRadius,
              border: plan.popular ? `2px solid ${theme.primaryColor}` : '1px solid transparent',
            }"
          >
            <div>
              <div class="flex items-center justify-between">
                <h3 class="text-xl font-bold">{{ plan.name }}</h3>
                <span
                  v-if="plan.popular"
                  class="rounded-full px-2.5 py-0.5 text-xs font-semibold text-white"
                  :style="{ backgroundColor: theme.primaryColor }"
                >
                  Популярный
                </span>
              </div>
              <div class="mt-4 flex items-baseline gap-1">
                <span class="text-3xl font-extrabold">{{ formatPlanPrice(String(plan.price || '')) }}</span>
                <span class="text-sm" :style="{ color: theme.mutedColor }">{{ plan.period }}</span>
              </div>
              <ul class="mt-6 space-y-2.5 text-sm">
                <li v-for="(feat, fi) in plan.features || []" :key="fi" class="flex items-center gap-2">
                  <Check class="h-4 w-4 shrink-0" :style="{ color: theme.primaryColor }" />
                  <span>{{ feat }}</span>
                </li>
              </ul>
            </div>
            <button
              type="button"
              @click="onPublicCtaClick"
              class="mt-8 w-full py-3 text-sm font-semibold text-white transition hover:opacity-90"
              :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
            >
              {{ plan.cta || 'Выбрать' }}
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- TESTIMONIALS -->
    <section v-else-if="block.type === 'testimonials'" class="px-6 py-16">
      <div class="mx-auto max-w-5xl">
        <h2 class="mb-10 text-center text-3xl font-bold">{{ block.data.title }}</h2>
        <div class="grid gap-6 md:grid-cols-2">
          <div
            v-for="(item, i) in block.data.items || []"
            :key="i"
            class="p-6"
            :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
          >
            <p class="text-base italic leading-relaxed">«{{ item.text }}»</p>
            <div class="mt-4">
              <div class="font-bold">{{ item.author }}</div>
              <div class="text-xs" :style="{ color: theme.mutedColor }">{{ item.role }}</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- FAQ -->
    <section v-else-if="block.type === 'faq'" class="px-6 py-16">
      <div class="mx-auto max-w-3xl">
        <h2 class="mb-8 text-center text-3xl font-bold">{{ block.data.title }}</h2>
        <div class="space-y-3">
          <div
            v-for="(item, i) in block.data.items || []"
            :key="i"
            class="overflow-hidden"
            :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
          >
            <button
              type="button"
              @click.stop="toggleFaq(i)"
              class="flex w-full items-center justify-between px-6 py-4 text-left font-semibold"
            >
              <span>{{ item.q }}</span>
              <ChevronDown
                class="h-4 w-4 transition-transform"
                :class="openFaqIndex === i ? 'rotate-180' : ''"
              />
            </button>
            <div v-if="openFaqIndex === i" class="px-6 pb-4 text-sm" :style="{ color: theme.mutedColor }">
              {{ item.a }}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section v-else-if="block.type === 'cta'" class="px-6 py-14">
      <div
        class="mx-auto max-w-5xl p-10 text-center md:p-14"
        :style="{
          background: `linear-gradient(135deg, ${theme.primaryColor}, ${theme.primaryColor}cc)`,
          borderRadius: theme.borderRadius,
          color: '#ffffff',
        }"
      >
        <h2 class="text-3xl font-extrabold md:text-4xl">{{ block.data.title }}</h2>
        <p class="mx-auto mt-3 max-w-xl text-base text-white/90">{{ block.data.subtitle }}</p>
        <div
          v-if="block.data.ctaMode === 'slide' || (theme.microControls !== 'classic' && block.data.ctaMode !== 'button')"
          class="mx-auto mt-8 max-w-sm"
          @click.stop
        >
          <SlideCommit
            :label="String(block.data.ctaText || 'Проведите для заявки')"
            loading-label="Отправляем..."
            success-label="Заявка отправлена!"
            accent-color="#0f172a"
            :on-commit="handleCtaCommit"
            :auto-reset-ms="2400"
          />
        </div>
        <button
          v-else
          type="button"
          class="mt-8 bg-white px-8 py-3.5 text-sm font-bold text-slate-900 shadow-lg transition hover:bg-slate-100"
          :style="{ borderRadius: theme.borderRadius }"
        >
          {{ block.data.ctaText }}
        </button>
      </div>
    </section>

    <!-- CONTACT -->
    <section id="sf-contact" v-else-if="block.type === 'contact'" class="px-6 py-16">
      <div class="mx-auto grid max-w-5xl gap-8 md:grid-cols-2">
        <div>
          <h2 class="text-3xl font-bold">{{ block.data.title }}</h2>
          <p class="mt-3 text-base" :style="{ color: theme.mutedColor }">{{ block.data.subtitle }}</p>
          <div class="mt-8 space-y-4 text-sm">
            <div v-if="block.data.phone" class="flex items-center gap-3">
              <Phone class="h-4 w-4" :style="{ color: theme.primaryColor }" />
              <span>{{ block.data.phone }}</span>
            </div>
            <div v-if="block.data.email" class="flex items-center gap-3">
              <Mail class="h-4 w-4" :style="{ color: theme.primaryColor }" />
              <span>{{ block.data.email }}</span>
            </div>
            <div v-if="block.data.address" class="flex items-center gap-3">
              <MapPin class="h-4 w-4" :style="{ color: theme.primaryColor }" />
              <span>{{ block.data.address }}</span>
            </div>
          </div>
        </div>

        <form
          @submit.prevent="submitDemoForm"
          class="space-y-4 p-6"
          :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
        >
          <input
            type="text"
            placeholder="Ваше имя"
            class="w-full border border-white/10 bg-black/15 px-4 py-2.5 text-sm outline-none"
            :style="{ borderRadius: theme.borderRadius }"
          />
          <input
            type="text"
            placeholder="Телефон или Telegram"
            class="w-full border border-white/10 bg-black/15 px-4 py-2.5 text-sm outline-none"
            :style="{ borderRadius: theme.borderRadius }"
          />
          <button
            type="submit"
            class="w-full py-3 text-sm font-semibold text-white transition hover:opacity-90"
            :style="{ backgroundColor: theme.primaryColor, borderRadius: theme.borderRadius }"
          >
            {{ contactSubmitted ? 'Заявка отправлена!' : block.data.buttonText || 'Отправить' }}
          </button>
        </form>
      </div>
    </section>

    <!-- LIQUID SHOWCASE -->
    <section v-else-if="block.type === 'liquid_showcase'" class="px-6 py-16">
      <div
        class="mx-auto grid max-w-6xl items-center gap-8 overflow-hidden p-8 md:grid-cols-12 md:p-10"
        :style="{ backgroundColor: theme.surfaceColor, borderRadius: theme.borderRadius }"
      >
        <div class="md:col-span-5">
          <div
            v-if="block.data.badge"
            class="mb-3 inline-block px-3 py-1 text-xs font-semibold uppercase tracking-wider"
            :style="{ backgroundColor: theme.bgColor, color: theme.primaryColor, borderRadius: '999px' }"
          >
            {{ block.data.badge }}
          </div>
          <h2 class="text-3xl font-bold leading-tight">{{ block.data.title }}</h2>
          <p class="mt-3 text-sm leading-relaxed" :style="{ color: theme.mutedColor }">
            {{ block.data.subtitle }}
          </p>
        </div>
        <div
          class="relative h-[320px] overflow-hidden md:col-span-7"
          :style="{ backgroundColor: theme.bgColor, borderRadius: theme.borderRadius }"
        >
          <LiquidCircles
            :items="block.data.items || []"
            :accent-color="theme.primaryColor"
          />
        </div>
      </div>
    </section>

    <!-- FOOTER -->
    <footer
      v-else-if="block.type === 'footer'"
      class="border-t px-6 py-10"
      :style="{ borderColor: theme.surfaceColor }"
    >
      <div class="mx-auto flex max-w-6xl flex-col items-center justify-between gap-4 text-sm md:flex-row">
        <div class="font-bold">{{ block.data.brand }}</div>
        <div :style="{ color: theme.mutedColor }">{{ block.data.copyright }}</div>
        <div class="flex gap-4" :style="{ color: theme.mutedColor }">
          <span v-for="(link, i) in block.data.links || []" :key="i">{{ link }}</span>
        </div>
      </div>
    </footer>
  </div>
</template>
