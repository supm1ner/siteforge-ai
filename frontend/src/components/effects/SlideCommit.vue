<script setup lang="ts">
import { computed, onBeforeUnmount, ref } from 'vue'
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
const thumbRef = ref<HTMLElement | null>(null)
const dragX = ref(0)
const maxDrag = ref(1)
const dragging = ref(false)
const state = ref<'idle' | 'loading' | 'success' | 'error'>('idle')
let startClientX = 0
let resetTimer: ReturnType<typeof setTimeout> | null = null

const progress = computed(() => Math.min(1, Math.max(0, dragX.value / maxDrag.value)))

function computeMaxDrag() {
  if (!trackRef.value) return 180
  const thumbW = thumbRef.value?.offsetWidth || 40
  return Math.max(40, trackRef.value.clientWidth - thumbW - 8)
}

function detachListeners() {
  window.removeEventListener('pointermove', onPointerMove)
  window.removeEventListener('pointerup', onPointerUp)
  window.removeEventListener('pointercancel', onPointerUp)
}

function onPointerDown(e: PointerEvent) {
  if (state.value !== 'idle' && state.value !== 'error') return
  e.preventDefault()
  state.value = 'idle'
  dragging.value = true
  maxDrag.value = computeMaxDrag()
  startClientX = e.clientX - dragX.value
  try {
    ;(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId)
  } catch {
    // fallback handled by window listeners
  }
  window.addEventListener('pointermove', onPointerMove, { passive: true })
  window.addEventListener('pointerup', onPointerUp)
  window.addEventListener('pointercancel', onPointerUp)
}

function onPointerMove(e: PointerEvent) {
  if (!dragging.value) return
  const nextX = e.clientX - startClientX
  dragX.value = Math.min(maxDrag.value, Math.max(0, nextX))
}

async function triggerCommit() {
  dragX.value = maxDrag.value
  state.value = 'loading'
  try {
    if (props.onCommit) {
      await props.onCommit()
    }
    state.value = 'success'
    emit('committed')
    if (props.autoResetMs > 0) {
      if (resetTimer) clearTimeout(resetTimer)
      resetTimer = setTimeout(() => {
        state.value = 'idle'
        dragX.value = 0
      }, props.autoResetMs)
    }
  } catch {
    state.value = 'error'
    dragX.value = 0
    if (resetTimer) clearTimeout(resetTimer)
    resetTimer = setTimeout(() => {
      if (state.value === 'error') state.value = 'idle'
    }, 1800)
  }
}

async function onPointerUp() {
  if (!dragging.value) return
  dragging.value = false
  detachListeners()

  if (progress.value >= 0.72) {
    await triggerCommit()
  } else {
    dragX.value = 0
  }
}

onBeforeUnmount(() => {
  detachListeners()
  if (resetTimer) clearTimeout(resetTimer)
})
</script>

<template>
  <div
    ref="trackRef"
    @dragstart.prevent
    class="relative flex h-12 w-full select-none items-center overflow-hidden rounded-full border p-1 transition-colors duration-300"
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
        transition: dragging ? 'none' : 'width 280ms cubic-bezier(0.22, 1, 0.36, 1)',
      }"
    />

    <!-- Center Label -->
    <div
      class="pointer-events-none flex w-full items-center justify-center gap-2 text-xs font-semibold tracking-wide transition-opacity duration-150"
      :style="{ opacity: state === 'idle' ? Math.max(0.15, 1 - progress * 0.85) : 1 }"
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
        <span class="pl-8 text-zinc-300">{{ label }}</span>
      </template>
    </div>

    <!-- Draggable Thumb -->
    <div
      v-if="state === 'idle' || state === 'error'"
      ref="thumbRef"
      role="slider"
      tabindex="0"
      :aria-valuenow="Math.round(progress * 100)"
      aria-valuemin="0"
      aria-valuemax="100"
      @pointerdown="onPointerDown"
      @keydown.enter.space.prevent="maxDrag = computeMaxDrag(); triggerCommit()"
      class="absolute left-1 top-1 flex h-10 w-10 cursor-grab items-center justify-center rounded-full text-white shadow-lg active:cursor-grabbing touch-none will-change-transform"
      :style="{
        backgroundColor: accentColor,
        transform: `translate3d(${dragX}px, 0, 0) scale(${dragging ? 1.05 : 1})`,
        transition: dragging
          ? 'none'
          : 'transform 300ms cubic-bezier(0.22, 1, 0.36, 1)',
      }"
    >
      <ChevronsRight class="h-4 w-4" :class="dragging ? '' : 'animate-pulse'" />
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
