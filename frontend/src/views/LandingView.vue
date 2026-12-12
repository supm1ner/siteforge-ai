<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ArrowRight, ArrowUpRight, Check } from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import ParticlesCanvas from '@/components/effects/ParticlesCanvas.vue'
import BlurText from '@/components/effects/BlurText.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import ShaderCard from '@/components/effects/ShaderCard.vue'
import SlideCommit from '@/components/effects/SlideCommit.vue'
import SpecularButton from '@/components/effects/SpecularButton.vue'
import LiquidCircles from '@/components/effects/LiquidCircles.vue'
import InteractiveAiDemos from '@/components/InteractiveAiDemos.vue'
import type { PlanConfig } from '@/types/site'

const plans = ref<PlanConfig[]>([])
const templatesCount = ref(36)
const blocksCount = ref(33)

async function simulateSlideCommitDemo() {
  await new Promise((r) => setTimeout(r, 600))
}

onMounted(async () => {
  try {
    const [plansRes, tplRes] = await Promise.all([
      apiFetch<{ plans: PlanConfig[] }>('/billing/plans'),
      apiFetch<{ templates: unknown[]; block_presets: unknown[] }>('/templates'),
    ])
    plans.value = plansRes.plans
    if (tplRes.templates?.length) templatesCount.value = tplRes.templates.length
    if (tplRes.block_presets?.length) blocksCount.value = tplRes.block_presets.length
  } catch {
    // ignore if backend not reachable
  }
})
</script>

<template>
  <main class="relative overflow-hidden bg-[#060608] text-zinc-100">
    <!-- Seamless top atmospheric backdrop (Aurora + Particles + Grid with smooth bottom fade) -->
    <div
      class="pointer-events-none absolute inset-x-0 top-0 h-[1120px] [mask-image:linear-gradient(to_bottom,black_50%,transparent_100%)]"
    >
      <div class="absolute inset-0 bg-hairline-grid [mask-image:radial-gradient(ellipse_at_top,black_25%,transparent_75%)]" />
      <AuroraBackground primary-color="#6366f1" secondary-color="#06b6d4" />
      <ParticlesCanvas color="#a5b4fc" :count="42" />
    </div>

    <!-- HERO SECTION -->
    <section class="relative mx-auto max-w-7xl px-4 pb-20 pt-28 sm:px-6 md:pt-32">
      <div class="mx-auto max-w-4xl text-center">
        <h1 class="text-4xl font-semibold leading-[1.08] tracking-[-0.035em] text-white sm:text-5xl md:text-6xl">
          <span><BlurText text="Сайты из текста" :step-ms="60" /></span>
          <br />
          <span><BlurText text="для бизнеса за" :delay-ms="110" :step-ms="60" /></span>{{ ' ' }}<span class="font-mono-accent text-[0.94em] font-semibold text-indigo-300"><BlurText text="5 минут" :delay-ms="190" :step-ms="60" /></span>
        </h1>

        <p class="mx-auto mt-5 max-w-xl text-base leading-relaxed text-zinc-400">
          Опишите задачу — редактор соберёт блоки, цвета и тексты.
          Дальше правьте детали визуально и публикуйте по ссылке.
        </p>

        <div class="mt-7 flex flex-wrap items-center justify-center gap-3.5">
          <router-link
            to="/dashboard"
            class="inline-flex items-center gap-2 rounded-full bg-white px-7 py-3.5 text-sm font-semibold text-zinc-950 shadow-[0_0_40px_rgba(255,255,255,0.18)] transition hover:bg-zinc-200"
          >
            Собрать первый сайт
            <ArrowRight class="h-4 w-4" />
          </router-link>
          <SpecularButton to="/templates" accent-color="#818cf8" variant="glass">
            <span>Коллекция шаблонов</span>
            <ArrowUpRight class="h-4 w-4 text-indigo-300" />
          </SpecularButton>
        </div>
      </div>

      <!-- INTERACTIVE LIVE PRODUCT PREVIEWER (4 Bespoke AI Demos) -->
      <div id="demos" class="mx-auto mt-12 max-w-6xl">
        <InteractiveAiDemos />
      </div>
    </section>

    <!-- METRICS STRIP -->
    <section class="border-y border-white/[0.07] bg-white/[0.015]">
      <div class="mx-auto grid max-w-7xl grid-cols-2 divide-x divide-white/[0.07] sm:grid-cols-4">
        <div class="px-6 py-7">
          <div class="font-mono-accent text-2xl font-bold text-white">{{ blocksCount }} блока</div>
          <div class="mt-1 text-xs text-zinc-400">От шапки и таймлайна до тарифов и FAQ</div>
        </div>
        <div class="px-6 py-7">
          <div class="font-mono-accent text-2xl font-bold text-white">{{ templatesCount }} шаблонов</div>
          <div class="mt-1 text-xs text-zinc-400">Разные палитры и сетки под ниши</div>
        </div>
        <div class="px-6 py-7">
          <div class="font-mono-accent text-2xl font-bold text-white">HTML</div>
          <div class="mt-1 text-xs text-zinc-400">Выгрузка чистого кода на тарифе Бизнес</div>
        </div>
        <div class="px-6 py-7">
          <div class="font-mono-accent text-2xl font-bold text-white">СБП / РФ</div>
          <div class="mt-1 text-xs text-zinc-400">Помесячная оплата через ЮKassa</div>
        </div>
      </div>
    </section>

    <!-- 01 / BENTO ARCHITECTURE -->
    <section id="features" class="mx-auto max-w-7xl px-4 py-24 sm:px-6">
      <div class="mb-14 max-w-2xl">
        <div class="font-mono-accent text-xs uppercase tracking-widest text-indigo-400">
          01 / Внутри конструктора
        </div>
        <h2 class="mt-3 text-3xl font-semibold tracking-[-0.03em] text-white sm:text-5xl">
          Всё, за что любят Wix и Tilda,
          <span class="font-mono-accent text-indigo-300">но быстрее</span>
        </h2>
      </div>

      <div class="grid gap-4 md:grid-cols-12">
        <!-- Bento 1 (7 cols) -->
        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-7">
          <div class="flex h-full flex-col justify-between">
            <div>
              <span class="font-mono-accent text-xs text-zinc-500">ГЕНЕРАТОР ПО ОПИСАНИЮ</span>
              <h3 class="mt-2 text-2xl font-semibold tracking-tight text-white">
                Промпт превращается в редактируемые блоки
              </h3>
              <p class="mt-3 max-w-xl text-sm leading-relaxed text-zinc-400">
                После генерации вы получаете не статичную картинку, а набор секций. Любой заголовок, тариф или список можно поправить в инспекторе или переписать точечно с ИИ.
              </p>
            </div>
            <div class="mt-8 flex flex-wrap gap-2">
              <span class="font-mono-accent rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs text-zinc-300">Header</span>
              <span class="font-mono-accent rounded-lg border border-indigo-500/40 bg-indigo-500/15 px-3 py-1.5 text-xs text-indigo-300">Hero + CTA</span>
              <span class="font-mono-accent rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs text-zinc-300">Stats</span>
              <span class="font-mono-accent rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs text-zinc-300">Pricing</span>
              <span class="font-mono-accent rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs text-zinc-300">FAQ</span>
              <span class="font-mono-accent rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs text-zinc-300">Contact</span>
            </div>
          </div>
        </SpotlightCard>

        <!-- Bento 2 (5 cols) -->
        <SpotlightCard spotlight-color="rgba(6, 182, 212, 0.16)" class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-5">
          <div class="flex h-full flex-col justify-between">
            <div>
              <span class="font-mono-accent text-xs text-zinc-500">VUE BITS ЭФФЕКТЫ</span>
              <h3 class="mt-2 text-2xl font-semibold tracking-tight text-white">
                Живой редактор и спецэффекты
              </h3>
              <p class="mt-3 text-sm leading-relaxed text-zinc-400">
                Включайте Aurora, Particles, BlurText, Spotlight, RubberSegment и SlideCommit для блоков прямо в настройках сайта.
              </p>
            </div>
            <div class="mt-6 space-y-3">
              <SlideCommit
                label="Проведите для теста SlideCommit"
                loading-label="Применяем стиль..."
                success-label="Эффект активирован!"
                :on-commit="simulateSlideCommitDemo"
                :auto-reset-ms="2200"
              />
            </div>
          </div>
        </SpotlightCard>

        <!-- Bento 3 (4 cols) -->
        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-4">
          <span class="font-mono-accent text-xs text-zinc-500">ШАБЛОНЫ</span>
          <h3 class="mt-2 text-xl font-semibold text-white">Готовые макеты</h3>
          <p class="mt-2.5 text-sm leading-relaxed text-zinc-400">
            Для SaaS, студий, кофеен, клиник и онлайн-школ. Выбирайте базу и адаптируйте под себя.
          </p>
        </SpotlightCard>

        <!-- Bento 4 (4 cols) -->
        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-4">
          <span class="font-mono-accent text-xs text-zinc-500">ПУБЛИКАЦИЯ</span>
          <h3 class="mt-2 text-xl font-semibold text-white">Ссылка и экспорт HTML</h3>
          <p class="mt-2.5 text-sm leading-relaxed text-zinc-400">
            Публикация на URL вида <code class="font-mono-accent text-zinc-200">/s/my-brand</code> в один клик и выгрузка HTML на тарифе Бизнес.
          </p>
        </SpotlightCard>

        <!-- Bento 5 (4 cols) -->
        <SpotlightCard class="rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-4">
          <span class="font-mono-accent text-xs text-zinc-500">ПОДПИСКА</span>
          <h3 class="mt-2 text-xl font-semibold text-white">ЮKassa и СБП</h3>
          <p class="mt-2.5 text-sm leading-relaxed text-zinc-400">
            Понятные лимиты на количество сайтов и генераций. Оплата российскими картами и по QR-коду СБП.
          </p>
        </SpotlightCard>

        <!-- Bento 6: Interactive Liquid Circles Showcase (12 cols) -->
        <div class="grid items-center gap-6 overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02] p-7 md:col-span-12 md:grid-cols-12 md:p-9">
          <div class="md:col-span-5">
            <span class="font-mono-accent text-xs text-indigo-400">LIQUID CIRCLES • ОРБИТЫ</span>
            <h3 class="mt-2 text-2xl font-semibold tracking-tight text-white sm:text-3xl">
              Интерактивные кольца
              <span class="font-mono-accent text-indigo-300">в библиотеке блоков</span>
            </h3>
            <p class="mt-3 text-sm leading-relaxed text-zinc-400">
              Потяните орбиты курсором: сферы с эффектом жидкого стекла реагируют на инерцию. Этот блок можно вставить на любой сайт прямо из редактора.
            </p>
            <div class="mt-6">
              <SpecularButton to="/templates" accent-color="#6366f1" variant="glass">
                <span>Открыть все шаблоны</span>
                <ArrowUpRight class="h-4 w-4 text-indigo-300" />
              </SpecularButton>
            </div>
          </div>
          <div class="relative h-[380px] overflow-hidden rounded-2xl border border-white/[0.06] bg-[#060608] md:col-span-7">
            <LiquidCircles />
          </div>
        </div>
      </div>
    </section>

    <!-- 02 / PRICING -->
    <section id="pricing" v-if="plans.length" class="border-t border-white/[0.07] py-24">
      <div class="mx-auto max-w-7xl px-4 sm:px-6">
        <div class="mb-14 flex flex-col justify-between gap-4 md:flex-row md:items-end">
          <div>
            <div class="font-mono-accent text-xs uppercase tracking-widest text-indigo-400">
              02 / Ежемесячная подписка
            </div>
            <h2 class="mt-3 text-3xl font-semibold tracking-[-0.03em] text-white sm:text-5xl">
              Тарифы
              <span class="font-mono-accent text-indigo-300">на месяц</span>
            </h2>
          </div>
          <p class="text-sm text-zinc-400">Оплата картой РФ или через СБП. Отмена в любой момент.</p>
        </div>

        <div class="grid gap-6 md:grid-cols-3">
          <component
            :is="plan.id === 'pro' ? ShaderCard : SpotlightCard"
            v-for="plan in plans"
            :key="plan.id"
            primary-color="#6366f1"
            secondary-color="#06b6d4"
            class="rounded-2xl border p-8 transition"
            :class="
              plan.id === 'pro'
                ? 'border-indigo-400/50 bg-[#0c0d12] shadow-[0_0_60px_rgba(99,102,241,0.16)]'
                : 'border-white/[0.08] bg-white/[0.02]'
            "
          >
            <div class="flex h-full flex-col justify-between">
              <div>
                <div class="flex items-center justify-between">
                  <h3 class="text-lg font-semibold text-white">{{ plan.name }}</h3>
                  <span
                    v-if="plan.id === 'pro'"
                    class="font-mono-accent rounded-full border border-indigo-400/30 bg-indigo-500/20 px-2.5 py-0.5 text-[11px] uppercase tracking-wider text-indigo-300"
                  >
                    Основной
                  </span>
                </div>
                <p class="mt-2 text-sm text-zinc-400">{{ plan.description }}</p>

                <div class="mt-7 flex items-baseline gap-1.5 border-b border-white/[0.07] pb-6">
                  <span class="font-mono-accent text-4xl font-bold text-white">{{ plan.price_rub }} ₽</span>
                  <span class="text-xs text-zinc-500">/ месяц</span>
                </div>

                <ul class="mt-6 space-y-3 text-sm text-zinc-300">
                  <li v-for="(feat, i) in plan.features" :key="i" class="flex items-start gap-2.5">
                    <Check class="mt-0.5 h-4 w-4 shrink-0 text-indigo-400" />
                    <span>{{ feat }}</span>
                  </li>
                </ul>
              </div>

              <div class="mt-8">
                <SpecularButton
                  v-if="plan.id !== 'pro'"
                  :to="plan.id === 'free' ? '/auth?mode=register' : '/billing'"
                  accent-color="#6366f1"
                  variant="glass"
                  class="w-full"
                >
                  <span>{{ plan.price_rub === 0 ? 'Начать бесплатно' : 'Подключить тариф' }}</span>
                  <ArrowUpRight class="h-4 w-4" />
                </SpecularButton>
                <router-link
                  v-else
                  to="/billing"
                  class="flex items-center justify-center gap-2 rounded-full bg-white py-3.5 text-sm font-semibold text-zinc-950 transition hover:bg-zinc-200"
                >
                  Подключить тариф
                  <ArrowUpRight class="h-4 w-4" />
                </router-link>
              </div>
            </div>
          </component>
        </div>
      </div>
    </section>

    <!-- FOOTER -->
    <footer class="border-t border-white/[0.07] bg-[#040406] py-16">
      <div class="mx-auto flex max-w-7xl flex-col items-start justify-between gap-8 px-4 sm:flex-row sm:items-center sm:px-6">
        <div>
          <div class="text-lg font-semibold text-white">SiteForge <span class="font-mono-accent text-indigo-300">AI</span></div>
          <p class="mt-1 text-xs text-zinc-500">Конструктор сайтов на Vue 3 и FastAPI с подпиской по СБП.</p>
        </div>
        <div class="flex flex-wrap gap-6 text-xs text-zinc-400">
          <router-link to="/templates" class="hover:text-white">Шаблоны</router-link>
          <router-link to="/dashboard" class="hover:text-white">Мои проекты</router-link>
          <router-link to="/billing" class="hover:text-white">Тарифы</router-link>
        </div>
      </div>
    </footer>
  </main>
</template>
