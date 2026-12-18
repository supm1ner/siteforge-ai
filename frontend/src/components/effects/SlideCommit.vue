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
    class="sc-track relative flex h-12 w-full select-none items-center overflow-hidden rounded-full border p-1 transition-colors duration-300"
    :class="[
      state === 'error' ? 'animate-shake border-rose-500/60 bg-rose-950/30' : '',
      state === 'success' ? 'border-emerald-400/70 bg-emerald-500/15' : 'border-white/15 bg-[#0c0d14]',
    ]"
  >
    <!-- Ambient flowing gradient shimmer on track -->
    <div
      v-if="state === 'idle'"
      class="sc-shimmer pointer-events-none absolute inset-0 rounded-full opacity-45"
    />

    <!-- Gradient progress trail behind thumb -->
    <div
      v-if="state === 'idle'"
      class="sc-gradient-flow pointer-events-none absolute inset-y-0 left-0 rounded-full opacity-75"
      :style="{
        width: `${dragX + 44}px`,
        transition: dragging ? 'none' : 'width 280ms cubic-bezier(0.22, 1, 0.36, 1)',
      }"
    />

    <!-- Center Label -->
    <div
      class="pointer-events-none relative z-10 flex w-full items-center justify-center gap-2 text-xs font-semibold tracking-wide transition-opacity duration-150"
      :style="{ opacity: state === 'idle' ? Math.max(0.2, 1 - progress * 0.85) : 1 }"
    >
      <template v-if="state === 'loading'">
        <Loader2 class="h-4 w-4 animate-spin text-cyan-300" />
        <span class="text-white">{{ loadingLabel }}</span>
      </template>
      <template v-else-if="state === 'success'">
        <Check class="h-4 w-4 text-emerald-300" />
        <span class="text-emerald-200">{{ successLabel }}</span>
      </template>
      <template v-else-if="state === 'error'">
        <X class="h-4 w-4 text-rose-400" />
        <span class="text-rose-300">{{ errorLabel }}</span>
      </template>
      <template v-else>
        <span class="sc-text-shimmer pl-8">{{ label }}</span>
      </template>
    </div>

    <!-- Gradient Draggable Thumb -->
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
      class="sc-gradient-flow absolute left-1 top-1 z-20 flex h-10 w-10 cursor-grab items-center justify-center rounded-full text-white shadow-[0_0_24px_rgba(99,102,241,0.55)] ring-1 ring-white/30 active:cursor-grabbing touch-none will-change-transform"
      :style="{
        transform: `translate3d(${dragX}px, 0, 0) scale(${dragging ? 1.07 : 1})`,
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
@keyframes scFlow {
  0% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
  100% {
    background-position: 0% 50%;
  }
}

@keyframes scTextSweep {
  0% {
    background-position: -150% 0;
  }
  100% {
    background-position: 250% 0;
  }
}

.sc-gradient-flow {
  background: linear-gradient(110deg, #6366f1 0%, #06b6d4 35%, #a855f7 70%, #6366f1 100%);
  background-size: 240% 240%;
  animation: scFlow 4.5s ease infinite;
}

.sc-shimmer {
  background: linear-gradient(
    110deg,
    rgba(99, 102, 241, 0.14) 0%,
    rgba(6, 182, 212, 0.24) 40%,
    rgba(168, 85, 247, 0.18) 70%,
    rgba(99, 102, 241, 0.14) 100%
  );
  background-size: 240% 100%;
  animation: scFlow 5.5s ease infinite;
}

.sc-text-shimmer {
  background: linear-gradient(90deg, #a1a1aa 0%, #ffffff 45%, #a5b4fc 55%, #a1a1aa 100%);
  background-size: 200% auto;
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  animation: scTextSweep 3.2s linear infinite;
}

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
