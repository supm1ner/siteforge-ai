<script setup lang="ts">
import { onMounted, onUnmounted, ref, watch } from 'vue'

const props = withDefaults(
  defineProps<{
    primaryColor?: string
    secondaryColor?: string
    enabled?: boolean
    speed?: number
  }>(),
  {
    primaryColor: '#6366f1',
    secondaryColor: '#06b6d4',
    enabled: true,
    speed: 0.75,
  },
)

const containerRef = ref<HTMLElement | null>(null)
const canvasRef = ref<HTMLCanvasElement | null>(null)

let rafId = 0
let gl: WebGLRenderingContext | null = null
let ro: ResizeObserver | null = null
let targetHover = 0
let currentHover = 0
let mouseX = 0.5
let mouseY = 0.5

function hexToRgb(hex: string): [number, number, number] {
  const clean = hex.replace('#', '')
  if (clean.length === 3) {
    return [
      parseInt(clean[0] + clean[0], 16) / 255,
      parseInt(clean[1] + clean[1], 16) / 255,
      parseInt(clean[2] + clean[2], 16) / 255,
    ]
  }
  if (clean.length === 6) {
    return [
      parseInt(clean.slice(0, 2), 16) / 255,
      parseInt(clean.slice(2, 4), 16) / 255,
      parseInt(clean.slice(4, 6), 16) / 255,
    ]
  }
  return [0.39, 0.4, 0.95]
}

const VERT = `
  attribute vec2 a_pos;
  varying vec2 v_uv;
  void main() {
    v_uv = a_pos * 0.5 + 0.5;
    gl_Position = vec4(a_pos, 0.0, 1.0);
  }
`

const FRAG = `
  precision mediump float;
  varying vec2 v_uv;
  uniform float u_time;
  uniform vec2 u_res;
  uniform vec2 u_mouse;
  uniform float u_hover;
  uniform vec3 u_c1;
  uniform vec3 u_c2;

  float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
  }

  float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    vec2 u = f * f * (3.0 - 2.0 * f);
    return mix(
      mix(hash(i + vec2(0.0, 0.0)), hash(i + vec2(1.0, 0.0)), u.x),
      mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x),
      u.y
    );
  }

  float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < 4; i++) {
      v += a * noise(p);
      p = p * 2.02 + vec2(1.7, 9.2);
      a *= 0.5;
    }
    return v;
  }

  void main() {
    vec2 uv = v_uv;
    float aspect = u_res.x / max(u_res.y, 1.0);
    vec2 p = vec2((uv.x - 0.5) * aspect, uv.y - 0.5);

    float t = u_time;
    vec2 q = vec2(fbm(p * 2.2 + vec2(0.0, -t * 0.35)), fbm(p * 2.2 + vec2(5.2, -t * 0.25)));
    float f = fbm(p * 2.5 + q * 1.4 + vec2(0.0, -t * 0.45));

    // Luminous rising flame / silk ribbon curves
    float wave = smoothstep(0.28, 0.85, f + (1.0 - uv.y) * 0.35);
    float ridge = pow(max(0.0, 1.0 - abs(f - 0.52) * 3.8), 2.2);

    // Subtle cursor glow
    float dMouse = length((uv - u_mouse) * vec2(aspect, 1.0));
    float cursorGlow = exp(-dMouse * 3.4) * (0.2 + 0.55 * u_hover);

    vec3 col = mix(u_c1, u_c2, clamp(q.x * 1.15, 0.0, 1.0));
    float intensity = (wave * 0.34 + ridge * 0.48 + cursorGlow * 0.45) * (0.72 + 0.35 * u_hover);

    // Vignette towards top and edges
    float edgeFade = smoothstep(0.0, 0.25, uv.x) * smoothstep(1.0, 0.75, uv.x);
    col *= intensity * (0.65 + 0.35 * edgeFade);

    gl_FragColor = vec4(col, clamp(intensity * 0.85, 0.0, 0.92));
  }
`

function cleanup() {
  cancelAnimationFrame(rafId)
  ro?.disconnect()
  ro = null
  gl = null
}

function initShader() {
  cleanup()
  if (!props.enabled) return
  const canvas = canvasRef.value
  const container = containerRef.value
  if (!canvas || !container) return

  const ctx = canvas.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: false })
  if (!ctx) return
  gl = ctx

  const compile = (type: number, src: string) => {
    const sh = ctx.createShader(type)
    if (!sh) return null
    ctx.shaderSource(sh, src)
    ctx.compileShader(sh)
    return sh
  }

  const vs = compile(ctx.VERTEX_SHADER, VERT)
  const fs = compile(ctx.FRAGMENT_SHADER, FRAG)
  if (!vs || !fs) return

  const prog = ctx.createProgram()
  if (!prog) return
  ctx.attachShader(prog, vs)
  ctx.attachShader(prog, fs)
  ctx.linkProgram(prog)
  ctx.useProgram(prog)

  const buf = ctx.createBuffer()
  ctx.bindBuffer(ctx.ARRAY_BUFFER, buf)
  ctx.bufferData(ctx.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), ctx.STATIC_DRAW)

  const posLoc = ctx.getAttribLocation(prog, 'a_pos')
  ctx.enableVertexAttribArray(posLoc)
  ctx.vertexAttribPointer(posLoc, 2, ctx.FLOAT, false, 0, 0)

  const uTime = ctx.getUniformLocation(prog, 'u_time')
  const uRes = ctx.getUniformLocation(prog, 'u_res')
  const uMouse = ctx.getUniformLocation(prog, 'u_mouse')
  const uHover = ctx.getUniformLocation(prog, 'u_hover')
  const uC1 = ctx.getUniformLocation(prog, 'u_c1')
  const uC2 = ctx.getUniformLocation(prog, 'u_c2')

  const resize = () => {
    if (!canvas || !container || !gl) return
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5)
    const w = Math.max(1, container.clientWidth)
    const h = Math.max(1, container.clientHeight)
    canvas.width = Math.floor(w * dpr)
    canvas.height = Math.floor(h * dpr)
    gl.viewport(0, 0, canvas.width, canvas.height)
  }

  resize()
  if (typeof ResizeObserver !== 'undefined') {
    ro = new ResizeObserver(resize)
    ro.observe(container)
  }

  const start = performance.now()
  const render = (now: number) => {
    if (!gl) return
    currentHover += (targetHover - currentHover) * 0.08
    const t = ((now - start) / 1000) * props.speed

    const c1 = hexToRgb(props.primaryColor)
    const c2 = hexToRgb(props.secondaryColor)

    gl.clearColor(0, 0, 0, 0)
    gl.clear(gl.COLOR_BUFFER_BIT)
    gl.uniform1f(uTime, t)
    gl.uniform2f(uRes, canvas.width, canvas.height)
    gl.uniform2f(uMouse, mouseX, 1.0 - mouseY)
    gl.uniform1f(uHover, currentHover)
    gl.uniform3f(uC1, c1[0], c1[1], c1[2])
    gl.uniform3f(uC2, c2[0], c2[1], c2[2])
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4)

    rafId = requestAnimationFrame(render)
  }
  rafId = requestAnimationFrame(render)
}

function onPointerMove(e: PointerEvent) {
  if (!containerRef.value || !props.enabled) return
  const rect = containerRef.value.getBoundingClientRect()
  mouseX = Math.min(1, Math.max(0, (e.clientX - rect.left) / Math.max(1, rect.width)))
  mouseY = Math.min(1, Math.max(0, (e.clientY - rect.top) / Math.max(1, rect.height)))
}

onMounted(initShader)
watch(() => props.enabled, initShader)
onUnmounted(cleanup)
</script>

<template>
  <div
    ref="containerRef"
    @pointerenter="targetHover = 1"
    @pointerleave="targetHover = 0"
    @pointermove="onPointerMove"
    class="relative overflow-hidden"
  >
    <canvas
      v-if="enabled"
      ref="canvasRef"
      class="pointer-events-none absolute inset-0 h-full w-full"
    />
    <div class="relative z-10 h-full">
      <slot />
    </div>
  </div>
</template>
