<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink } from 'vue-router'

const props = withDefaults(
  defineProps<{
    to?: string
    type?: 'button' | 'submit' | 'reset'
    accentColor?: string
    variant?: 'glass' | 'solid'
    borderRadius?: string
    enabled?: boolean
  }>(),
  {
    type: 'button',
    accentColor: '#818cf8',
    variant: 'glass',
    borderRadius: '9999px',
    enabled: true,
  },
)

const btnRef = ref<any>(null)
const hovered = ref(false)
const flashed = ref(false)
const pos = ref({ x: 50, y: 50 })

function onPointerMove(e: PointerEvent) {
  if (!btnRef.value || !props.enabled) return
  const el: HTMLElement | null =
    btnRef.value instanceof HTMLElement ? btnRef.value : btnRef.value?.$el || null
  if (!el) return
  const rect = el.getBoundingClientRect()
  pos.value = {
    x: e.clientX - rect.left,
    y: e.clientY - rect.top,
  }
}

function onClick() {
  if (!props.enabled) return
  flashed.value = true
  setTimeout(() => {
    flashed.value = false
  }, 320)
}
</script>

<template>
  <component
    :is="to ? RouterLink : 'button'"
    ref="btnRef"
    :to="to"
    :type="to ? undefined : type"
    @pointerenter="hovered = true"
    @pointerleave="hovered = false"
    @pointermove="onPointerMove"
    @click="onClick"
    class="specular-btn group relative inline-flex items-center justify-center overflow-hidden p-[1.5px] font-semibold transition-transform duration-150 active:scale-[0.97]"
    :style="{ borderRadius }"
  >
    <!-- Ambient sweeping specular rim (idle) -->
    <span
      v-if="enabled"
      class="specular-sweep pointer-events-none absolute -inset-[100%] transition-opacity duration-300"
      :class="hovered ? 'opacity-25' : 'opacity-75'"
      :style="{
        background: `conic-gradient(from 0deg, transparent 0deg, transparent 250deg, ${accentColor} 305deg, #ffffff 330deg, transparent 360deg)`,
      }"
    />

    <!-- Cursor-tracking specular edge hotspot (hover) -->
    <span
      v-if="enabled"
      class="pointer-events-none absolute inset-0 transition-opacity duration-200"
      :style="{
        opacity: hovered ? 1 : 0,
        background: `radial-gradient(120px circle at ${pos.x}px ${pos.y}px, rgba(255,255,255,0.95), ${accentColor} 45%, transparent 72%)`,
      }"
    />

    <!-- Inner glass / solid surface -->
    <span
      class="relative z-10 flex w-full items-center justify-center gap-2 px-6 py-3 text-sm backdrop-blur-md transition-colors duration-200"
      :style="{
        borderRadius: `calc(${borderRadius} - 1.5px)`,
        backgroundColor: variant === 'solid' ? accentColor : 'rgba(12, 13, 18, 0.88)',
        color: '#ffffff',
      }"
    >
      <!-- Top bevel specular hairline -->
      <span
        v-if="enabled"
        class="pointer-events-none absolute inset-x-4 top-0 h-px bg-gradient-to-r from-transparent via-white/45 to-transparent"
      />

      <!-- Click flash -->
      <span
        v-if="enabled"
        class="pointer-events-none absolute inset-0 bg-white transition-opacity duration-300"
        :style="{ opacity: flashed ? 0.22 : 0 }"
      />

      <slot />
    </span>
  </component>
</template>

<style scoped>
.specular-sweep {
  animation: specular-orbit 4.5s linear infinite;
}

@keyframes specular-orbit {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}
</style>
