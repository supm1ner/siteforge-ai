<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'

export interface LiquidOrbitItem {
  label: string
  color: string
  sub?: string
}

const props = withDefaults(
  defineProps<{
    items?: LiquidOrbitItem[]
    accentColor?: string
    speed?: number
    interactive?: boolean
    backgroundMode?: boolean
  }>(),
  {
    accentColor: '#6366f1',
    speed: 1,
    interactive: true,
    backgroundMode: false,
  },
)

const defaultItems: LiquidOrbitItem[] = [
  { label: 'SaaS', color: '#6366f1', sub: 'AI' },
  { label: 'Кофе', color: '#d97706', sub: 'Кафе' },
  { label: 'Арх', color: '#eab308', sub: 'Студия' },
  { label: 'Курс', color: '#10b981', sub: 'EdTech' },
  { label: 'Бьюти', color: '#e11d48', sub: 'Салон' },
  { label: 'Спорт', color: '#84cc16', sub: 'Фитнес' },
  { label: 'Бренд', color: '#3b82f6', sub: 'Магазин' },
  { label: 'Агент', color: '#8b5cf6', sub: 'Дизайн' },
  { label: 'Клиника', color: '#0ea5e9', sub: 'Мед' },
  { label: 'Право', color: '#f59e0b', sub: 'Юрист' },
  { label: 'Финанс', color: '#14b8a6', sub: 'B2B' },
  { label: 'Музыка', color: '#ec4899', sub: 'Арт' },
]

const orbList = computed(() => (props.items && props.items.length ? props.items : defaultItems))

// Split items across 3 concentric rings
const rings = computed(() => {
  const list = orbList.value
  const r1 = [0, 1, 2, 3].map((i) => list[i % list.length])
  const r2 = [4, 5, 6, 7, 8, 9].map((i) => list[i % list.length])
  const r3 = [10, 11, 0, 2, 4, 6, 8, 10].map((i) => list[i % list.length])
  return [
    { radius: 74, size: 48, dir: 1, factor: 1.15, items: r1 },
    { radius: 126, size: 52, dir: -1, factor: 0.85, items: r2 },
    { radius: 174, size: 54, dir: 1, factor: 0.6, items: r3 },
  ]
})

const containerRef = ref<HTMLElement | null>(null)
const filterId = `liquid-circles-goo-${Math.random().toString(36).slice(2, 8)}`
const baseAngle = ref(0)
const dragOffset = ref(0)
let velocity = 0
let dragging = false
let lastAngle = 0
let rafId = 0

function pointerAngle(e: PointerEvent): number {
  if (!containerRef.value) return 0
  const rect = containerRef.value.getBoundingClientRect()
  const cx = rect.left + rect.width / 2
  const cy = rect.top + rect.height / 2
  return (Math.atan2(e.clientY - cy, e.clientX - cx) * 180) / Math.PI
}

function onPointerDown(e: PointerEvent) {
  if (!props.interactive) return
  dragging = true
  velocity = 0
  lastAngle = pointerAngle(e)
  ;(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId)
}

function onPointerMove(e: PointerEvent) {
  if (!dragging) return
  const next = pointerAngle(e)
  let delta = next - lastAngle
  if (delta > 180) delta -= 360
  if (delta < -180) delta += 360
  dragOffset.value += delta
  velocity = delta
  lastAngle = next
}

function onPointerUp() {
  dragging = false
}

onMounted(() => {
  let prev = performance.now()
  function loop(now: number) {
    const dt = Math.min(0.05, (now - prev) / 1000)
    prev = now

    baseAngle.value += dt * 16 * props.speed
    if (!dragging && Math.abs(velocity) > 0.01) {
      dragOffset.value += velocity
      velocity *= 0.94
    }
    rafId = requestAnimationFrame(loop)
  }
  rafId = requestAnimationFrame(loop)
})

onUnmounted(() => {
  cancelAnimationFrame(rafId)
})

function getOrbPosition(ringRadius: number, ringDir: number, ringFactor: number, idx: number, total: number) {
  const angleDeg = (360 / total) * idx + (baseAngle.value * ringFactor + dragOffset.value) * ringDir
  const rad = (angleDeg * Math.PI) / 180
  const x = Math.cos(rad) * ringRadius
  const y = Math.sin(rad) * ringRadius
  return { x, y }
}
</script>

<template>
  <div
    ref="containerRef"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerUp"
    class="relative flex h-full w-full select-none items-center justify-center overflow-hidden touch-none"
    :class="interactive ? 'cursor-grab active:cursor-grabbing' : 'pointer-events-none'"
  >
    <!-- SVG Gooey Liquid Metaball Filter -->
    <svg class="pointer-events-none absolute h-0 w-0" aria-hidden="true">
      <defs>
        <filter :id="filterId">
          <feGaussianBlur in="SourceGraphic" stdDeviation="11" result="blur" />
          <feColorMatrix
            in="blur"
            mode="matrix"
            values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9"
            result="goo"
          />
          <feBlend in="SourceGraphic" in2="goo" />
        </filter>
      </defs>
    </svg>

    <!-- 3D Tilted Concentric Field -->
    <div
      class="relative flex items-center justify-center"
      :style="{
        transform: backgroundMode
          ? 'perspective(900px) rotateX(24deg) scale(1.18)'
          : 'perspective(900px) rotateX(16deg)',
      }"
    >
      <!-- Subtle Concentric Orbit Rings -->
      <div
        v-for="(ring, rIdx) in rings"
        :key="`track-${rIdx}`"
        class="pointer-events-none absolute rounded-full border border-white/[0.06]"
        :style="{
          width: `${ring.radius * 2}px`,
          height: `${ring.radius * 2}px`,
        }"
      />

      <!-- Liquid Metaball Glow Layer (melts orbs along motion & rim) -->
      <div
        class="pointer-events-none absolute inset-0 flex items-center justify-center opacity-55"
        :style="{ filter: `url(#${filterId})` }"
      >
        <template v-for="(ring, rIdx) in rings" :key="`goo-${rIdx}`">
          <div
            v-for="(item, oIdx) in ring.items"
            :key="`goo-orb-${rIdx}-${oIdx}`"
            class="absolute rounded-full"
            :style="{
              width: `${ring.size + 12}px`,
              height: `${ring.size + 12}px`,
              background: `radial-gradient(circle at 30% 30%, ${item.color}, ${accentColor})`,
              transform: `translate3d(${getOrbPosition(ring.radius, ring.dir, ring.factor, oIdx, ring.items.length).x}px, ${getOrbPosition(ring.radius, ring.dir, ring.factor, oIdx, ring.items.length).y}px, 0)`,
            }"
          />
        </template>
      </div>

      <!-- Crisp Frosted Glass Orbs Layer -->
      <template v-for="(ring, rIdx) in rings" :key="`orbs-${rIdx}`">
        <div
          v-for="(item, oIdx) in ring.items"
          :key="`orb-${rIdx}-${oIdx}`"
          class="absolute flex flex-col items-center justify-center rounded-full border border-white/25 shadow-[0_8px_32px_rgba(0,0,0,0.45)] backdrop-blur-md"
          :style="{
            width: `${ring.size}px`,
            height: `${ring.size}px`,
            background: `linear-gradient(145deg, rgba(255,255,255,0.22), ${item.color}66)`,
            transform: `translate3d(${getOrbPosition(ring.radius, ring.dir, ring.factor, oIdx, ring.items.length).x}px, ${getOrbPosition(ring.radius, ring.dir, ring.factor, oIdx, ring.items.length).y}px, 0)`,
          }"
        >
          <span
            v-if="!backgroundMode"
            class="text-[10px] font-bold leading-none tracking-tight text-white drop-shadow"
          >
            {{ item.label }}
          </span>
          <span
            v-if="!backgroundMode && item.sub"
            class="font-mono-accent mt-0.5 text-[9px] uppercase text-white/80"
          >
            {{ item.sub }}
          </span>
        </div>
      </template>

      <!-- Center Glass Core -->
      <div
        v-if="!backgroundMode"
        class="relative z-10 flex h-16 w-16 items-center justify-center rounded-full border border-white/25 bg-white/10 shadow-[0_0_40px_rgba(99,102,241,0.45)] backdrop-blur-xl"
      >
        <span class="font-mono-accent text-sm font-bold tracking-wider text-white">AI</span>
      </div>
    </div>

    <!-- Liquid Glass Edge Refraction & Fade Mask -->
    <div
      class="pointer-events-none absolute inset-0"
      style="
        background: radial-gradient(circle at center, transparent 42%, rgba(6, 6, 8, 0.72) 82%, rgba(6, 6, 8, 0.96) 100%);
      "
    />
    <div
      v-if="!backgroundMode"
      class="pointer-events-none absolute inset-0 rounded-2xl ring-1 ring-inset ring-white/10 backdrop-blur-[0.5px]"
    />

    <div
      v-if="interactive && !backgroundMode"
      class="font-mono-accent pointer-events-none absolute bottom-3 right-3 rounded-full border border-white/10 bg-black/50 px-3 py-1 text-[11px] text-zinc-300 backdrop-blur-md"
    >
      Потяните, чтобы раскрутить
    </div>
  </div>
</template>
