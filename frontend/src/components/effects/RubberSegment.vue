<script setup lang="ts">
import { nextTick, onMounted, onUnmounted, ref, watch } from 'vue'

export interface SegmentOption {
  value: string
  label: string
}

const props = withDefaults(
  defineProps<{
    modelValue: string
    options: SegmentOption[]
    accentColor?: string
    size?: 'sm' | 'md'
  }>(),
  {
    accentColor: '#ffffff',
    size: 'md',
  },
)

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()

function isLightHex(hex: string): boolean {
  const clean = hex.replace('#', '')
  if (clean.length === 3) {
    const r = parseInt(clean[0] + clean[0], 16)
    const g = parseInt(clean[1] + clean[1], 16)
    const b = parseInt(clean[2] + clean[2], 16)
    return (r * 299 + g * 587 + b * 114) / 1000 > 160
  }
  if (clean.length === 6) {
    const r = parseInt(clean.slice(0, 2), 16)
    const g = parseInt(clean.slice(2, 4), 16)
    const b = parseInt(clean.slice(4, 6), 16)
    return (r * 299 + g * 587 + b * 114) / 1000 > 160
  }
  return false
}

const containerRef = ref<HTMLElement | null>(null)
const itemRefs = ref<HTMLElement[]>([])

const thumbLeft = ref(0)
const thumbWidth = ref(0)
const stretchWidth = ref(0)
const isStretching = ref(false)
const initialized = ref(false)
let stretchTimer: number | undefined
let ro: ResizeObserver | null = null

function setItemRef(el: any, idx: number) {
  if (el) itemRefs.value[idx] = el
}

function measure(animateStretch = false) {
  const idx = props.options.findIndex((o) => o.value === props.modelValue)
  const target = itemRefs.value[idx]
  if (!target) return

  const newLeft = target.offsetLeft
  const newWidth = target.offsetWidth

  if (!initialized.value || !animateStretch) {
    thumbLeft.value = newLeft
    thumbWidth.value = newWidth
    stretchWidth.value = newWidth
    initialized.value = true
    return
  }

  const prevLeft = thumbLeft.value
  const prevWidth = thumbWidth.value
  const minLeft = Math.min(prevLeft, newLeft)
  const maxRight = Math.max(prevLeft + prevWidth, newLeft + newWidth)
  const spanWidth = maxRight - minLeft

  clearTimeout(stretchTimer)
  isStretching.value = true
  thumbLeft.value = minLeft
  stretchWidth.value = spanWidth

  stretchTimer = window.setTimeout(() => {
    thumbLeft.value = newLeft
    thumbWidth.value = newWidth
    stretchWidth.value = newWidth
    isStretching.value = false
  }, 115)
}

watch(
  () => props.modelValue,
  () => {
    nextTick(() => measure(true))
  },
)

watch(
  () => props.options,
  () => {
    nextTick(() => measure(false))
  },
  { deep: true },
)

onMounted(() => {
  nextTick(() => measure(false))
  if (containerRef.value && typeof ResizeObserver !== 'undefined') {
    ro = new ResizeObserver(() => measure(false))
    ro.observe(containerRef.value)
  }
})

onUnmounted(() => {
  clearTimeout(stretchTimer)
  ro?.disconnect()
})
</script>

<template>
  <div
    ref="containerRef"
    class="relative inline-flex select-none items-center rounded-full border border-white/10 bg-white/[0.04] p-1 backdrop-blur-md"
  >
    <!-- Elastic rubber thumb -->
    <div
      v-if="initialized"
      class="pointer-events-none absolute bottom-1 top-1 rounded-full shadow-md"
      :style="{
        left: `${thumbLeft}px`,
        width: `${stretchWidth}px`,
        backgroundColor: accentColor,
        transform: isStretching ? 'scaleY(0.84)' : 'scaleY(1)',
        transition: isStretching
          ? 'left 115ms cubic-bezier(0.2, 0.8, 0.2, 1), width 115ms cubic-bezier(0.2, 0.8, 0.2, 1), transform 115ms ease-out'
          : 'left 320ms cubic-bezier(0.34, 1.56, 0.64, 1), width 320ms cubic-bezier(0.34, 1.56, 0.64, 1), transform 340ms cubic-bezier(0.34, 1.56, 0.64, 1)',
      }"
    />

    <button
      v-for="(opt, idx) in options"
      :key="opt.value"
      :ref="(el) => setItemRef(el, idx)"
      type="button"
      @click="emit('update:modelValue', opt.value)"
      class="relative z-10 rounded-full font-medium transition-colors duration-200"
      :class="[
        size === 'sm' ? 'px-3 py-1 text-[11px]' : 'px-3.5 py-1.5 text-xs',
        modelValue === opt.value
          ? isLightHex(accentColor)
            ? 'text-zinc-950 font-semibold'
            : 'text-white font-semibold'
          : 'text-zinc-400 hover:text-white',
      ]"
    >
      {{ opt.label }}
    </button>
  </div>
</template>
