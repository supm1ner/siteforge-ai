<script setup lang="ts">
withDefaults(
  defineProps<{
    text: string
    speedSec?: number
  }>(),
  {
    speedSec: 3.5,
  },
)
</script>

<template>
  <span
    class="shiny-text inline-block bg-clip-text text-transparent"
    :style="{ '--shiny-speed': `${speedSec}s` }"
  >
    {{ text }}
  </span>
</template>

<style scoped>
.shiny-text {
  background-image: linear-gradient(
    115deg,
    rgba(255, 255, 255, 0.55) 35%,
    rgba(255, 255, 255, 1) 50%,
    rgba(255, 255, 255, 0.55) 65%
  );
  background-size: 250% 100%;
  animation: shiny-sweep var(--shiny-speed, 3.5s) linear infinite;
}

@keyframes shiny-sweep {
  0% {
    background-position: 150% 0;
  }
  100% {
    background-position: -150% 0;
  }
}
</style>
