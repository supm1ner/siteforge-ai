<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'

const props = withDefaults(
  defineProps<{
    color?: string
    count?: number
  }>(),
  {
    color: '#a5b4fc',
    count: 42,
  },
)

const canvasRef = ref<HTMLCanvasElement | null>(null)
let rafId = 0

interface Particle {
  x: number
  y: number
  vx: number
  vy: number
  r: number
  alpha: number
}

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  let width = 0
  let height = 0
  const particles: Particle[] = []

  function resize() {
    if (!canvas) return
    width = canvas.clientWidth
    height = canvas.clientHeight
    canvas.width = width * window.devicePixelRatio
    canvas.height = height * window.devicePixelRatio
    ctx?.setTransform(window.devicePixelRatio, 0, 0, window.devicePixelRatio, 0, 0)
  }

  resize()
  window.addEventListener('resize', resize)

  for (let i = 0; i < props.count; i++) {
    particles.push({
      x: Math.random() * width,
      y: Math.random() * height,
      vx: (Math.random() - 0.5) * 0.35,
      vy: (Math.random() - 0.5) * 0.35,
      r: Math.random() * 1.6 + 0.6,
      alpha: Math.random() * 0.45 + 0.15,
    })
  }

  function tick() {
    if (!ctx) return
    ctx.clearRect(0, 0, width, height)
    for (const p of particles) {
      p.x += p.vx
      p.y += p.vy
      if (p.x < 0) p.x = width
      if (p.x > width) p.x = 0
      if (p.y < 0) p.y = height
      if (p.y > height) p.y = 0

      ctx.beginPath()
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2)
      ctx.fillStyle = props.color
      ctx.globalAlpha = p.alpha
      ctx.fill()
    }
    ctx.globalAlpha = 1
    rafId = requestAnimationFrame(tick)
  }

  rafId = requestAnimationFrame(tick)

  onUnmounted(() => {
    cancelAnimationFrame(rafId)
    window.removeEventListener('resize', resize)
  })
})
</script>

<template>
  <canvas ref="canvasRef" class="pointer-events-none absolute inset-0 h-full w-full" />
</template>
