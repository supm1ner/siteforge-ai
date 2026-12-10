<script setup lang="ts">
import { ref } from 'vue'

withDefaults(
  defineProps<{
    spotlightColor?: string
    enabled?: boolean
  }>(),
  {
    spotlightColor: 'rgba(99, 102, 241, 0.18)',
    enabled: true,
  },
)

const cardRef = ref<HTMLElement | null>(null)
const pos = ref({ x: 0, y: 0 })
const opacity = ref(0)

function onMove(e: MouseEvent) {
  if (!cardRef.value) return
  const rect = cardRef.value.getBoundingClientRect()
  pos.value = {
    x: e.clientX - rect.left,
    y: e.clientY - rect.top,
  }
  opacity.value = 1
}

function onLeave() {
  opacity.value = 0
}
</script>

<template>
  <div
    ref="cardRef"
    @mousemove="enabled ? onMove($event) : undefined"
    @mouseleave="enabled ? onLeave() : undefined"
    class="relative overflow-hidden"
  >
    <div
      v-if="enabled"
      class="pointer-events-none absolute -inset-px transition-opacity duration-300"
      :style="{
        opacity,
        background: `radial-gradient(420px circle at ${pos.x}px ${pos.y}px, ${spotlightColor}, transparent 60%)`,
      }"
    />
    <div class="relative z-10 h-full">
      <slot />
    </div>
  </div>
</template>
