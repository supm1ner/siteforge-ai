<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'

const props = withDefaults(
  defineProps<{
    text: string
    delayMs?: number
    stepMs?: number
  }>(),
  {
    delayMs: 0,
    stepMs: 55,
  },
)

const visible = ref(false)
const words = computed(() => props.text.split(' '))

function trigger() {
  visible.value = false
  requestAnimationFrame(() => {
    setTimeout(() => {
      visible.value = true
    }, props.delayMs + 20)
  })
}

onMounted(trigger)
watch(() => props.text, trigger)
</script>

<template>
  <span class="inline">
    <span
      v-for="(word, idx) in words"
      :key="`${idx}-${word}`"
      class="inline-block transition-all duration-700 ease-out will-change-transform"
      :style="{
        transitionDelay: `${idx * stepMs}ms`,
        filter: visible ? 'blur(0px)' : 'blur(10px)',
        opacity: visible ? 1 : 0,
        transform: visible ? 'translateY(0)' : 'translateY(12px)',
      }"
    >
      {{ word }}<span v-if="idx < words.length - 1">&nbsp;</span>
    </span>
  </span>
</template>
