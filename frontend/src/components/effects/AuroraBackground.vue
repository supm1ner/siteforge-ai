<script setup lang="ts">
withDefaults(
  defineProps<{
    primaryColor?: string
    secondaryColor?: string
  }>(),
  {
    primaryColor: '#6366f1',
    secondaryColor: '#06b6d4',
  },
)
</script>

<template>
  <div class="pointer-events-none absolute inset-0 overflow-hidden">
    <div
      class="aurora-blob-1 absolute -left-1/4 -top-1/2 h-[140%] w-[90%] rounded-full opacity-25 blur-[110px]"
      :style="{ background: `radial-gradient(circle, ${primaryColor}, transparent 70%)` }"
    />
    <div
      class="aurora-blob-2 absolute -right-1/4 -top-1/3 h-[120%] w-[80%] rounded-full opacity-20 blur-[120px]"
      :style="{ background: `radial-gradient(circle, ${secondaryColor}, transparent 70%)` }"
    />
  </div>
</template>

<style scoped>
.aurora-blob-1 {
  animation: aurora-drift-1 14s ease-in-out infinite alternate;
}
.aurora-blob-2 {
  animation: aurora-drift-2 18s ease-in-out infinite alternate;
}

@keyframes aurora-drift-1 {
  0% {
    transform: translate(0, 0) scale(1);
  }
  100% {
    transform: translate(12%, 8%) scale(1.12);
  }
}

@keyframes aurora-drift-2 {
  0% {
    transform: translate(0, 0) scale(1.05);
  }
  100% {
    transform: translate(-10%, 10%) scale(0.95);
  }
}
</style>
