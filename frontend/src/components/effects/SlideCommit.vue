<script setup lang="ts">
import { computed, ref } from 'vue'
import { Check, ChevronsRight, Loader2, X } from 'lucide-vue-next'

const props = withDefaults(
  defineProps<{
    label?: string
    loadingLabel?: string
    successLabel?: string
    errorLabel?: string
    accentColor?: string
    onCommit?: () => Promise<void> | void
    autoResetMs?: number
  }>(),
  {
    label: 'Проведите для подтверждения',
    loadingLabel: 'Выполняется...',
    successLabel: 'Подтверждено',
    errorLabel: 'Ошибка, попробуйте снова',
    accentColor: '#6366f1',
    autoResetMs: 0,
  },
)

const emit = defineEmits<{
  (e: 'committed'): void
}>()

const trackRef = ref<HTMLElement | null>(null)
const dragX = ref(0)
const maxDrag = ref(1)
const dragging = ref(false)
const state = ref<'idle' | 'loading' | 'success' | 'error'>('idle')
let startClientX = 0

const progress = computed(() => Math.min(1, Math.max(0, dragX.value / maxDrag.value)))

function computeMaxDrag() {
  if (!trackRef.value) return 180
  return Math.max(40, trackRef.value.clientWidth - 48)
}

function onPointerDown(e: PointerEvent) {
  if (state.value !== 'idle' && state.value !== 'error') return
  state.value = 'idle'
  dragging.value = true
  maxDrag.value = computeMaxDrag()
  startClientX = e.clientX - dragX.value
  ;(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId)
}

function onPointerMove(e: PointerEvent) {
  if (!dragging.value) return
  const nextX = e.clientX - startClientX
  dragX.value = Math.min(maxDrag.value, Math.max(0, nextX))
}

async function onPointerUp() {
  if (!dragging.value) return
  dragging.value = false

  if (progress.value >= 0.82) {
    dragX.value = maxDrag.value
    state.value = 'loading'
    try {
      if (props.onCommit) {
        await props.onCommit()
      }
      state.value = 'success'
      emit('committed')
      if (props.autoResetMs > 0) {
        setTimeout(() => {
          state.value = 'idle'
          dragX.value = 0
        }, props.autoResetMs)
      }
    } catch {
      state.value = 'error'
      dragX.value = 0
      setTimeout(() => {
        if (state.value === 'error') state.value = 'idle'
      }, 1800)
    }
  } else {
    dragX.value = 0
  }
}
</script>

<template>
  <div
    ref="trackRef"
    class="relative flex h-12 w-full select-none items-center overflow-hidden rounded-full border p-1 transition-all duration-300"
    :class="[
      state === 'error' ? 'animate-shake border-rose-500/60 bg-rose-950/30' : '',
      state === 'success' ? 'border-emerald-500/60 bg-emerald-500/15' : 'border-white/15 bg-white/[0.04]',
    ]"
  >
    <!-- Progress fill -->
    <div
      v-if="state === 'idle'"
      class="pointer-events-none absolute inset-y-0 left-0 rounded-full opacity-25"
      :style="{
        width: `${dragX + 44}px`,
        backgroundColor: accentColor,
        transition: dragging ? 'none' : 'width 320ms cubic-bezier(0.34, 1.56, 0.64, 1)',
      }"
    />

    <!-- Center Label -->
    <div
      class="pointer-events-none flex w-full items-center justify-center gap-2 text-xs font-semibold tracking-wide transition-opacity duration-200"
      :style="{ opacity: state === 'idle' ? 1 - progress * 0.85 : 1 }"
    >
      <template v-if="state === 'loading'">
        <Loader2 class="h-4 w-4 animate-spin text-indigo-300" />
        <span class="text-zinc-200">{{ loadingLabel }}</span>
      </template>
      <template v-else-if="state === 'success'">
        <Check class="h-4 w-4 text-emerald-400" />
        <span class="text-emerald-300">{{ successLabel }}</span>
      </template>
      <template v-else-if="state === 'error'">
        <X class="h-4 w-4 text-rose-400" />
        <span class="text-rose-300">{{ errorLabel }}</span>
      </template>
      <template v-else>
        <span class="pl-6 text-zinc-300">{{ label }}</span>
      </template>
    </div>

    <!-- Draggable Thumb -->
    <div
      v-if="state === 'idle' || state === 'error'"
      @pointerdown="onPointerDown"
      @pointermove="onPointerMove"
      @pointerup="onPointerUp"
      @pointercancel="onPointerUp"
      class="absolute left-1 top-1 flex h-10 w-10 cursor-grab items-center justify-center rounded-full text-white shadow-lg active:cursor-grabbing touch-none"
      :style="{
        backgroundColor: accentColor,
        transform: `translateX(${dragX}px) scale(${dragging ? 1.06 : 1})`,
        transition: dragging
          ? 'transform 120ms ease'
          : 'transform 360ms cubic-bezier(0.34, 1.56, 0.64, 1)',
      }"
    >
      <ChevronsRight class="h-4 w-4 animate-pulse" />
    </div>
  </div>
</template>

<style scoped>
@keyframes shake {
  0%,
  100% {
    transform: translateX(0);
  }
  20% {
    transform: translateX(-6px);
  }
  40% {
    transform: translateX(6px);
  }
  60% {
    transform: translateX(-4px);
  }
  80% {
    transform: translateX(4px);
  }
}

.animate-shake {
  animation: shake 0.42s ease-in-out;
}
</style>
