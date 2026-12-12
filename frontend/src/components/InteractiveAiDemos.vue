<script setup lang="ts">
import { computed, ref } from 'vue'
import { ArrowRight, ArrowUpRight, MapPin, Sparkles } from 'lucide-vue-next'
import RubberSegment from '@/components/effects/RubberSegment.vue'

const activeDemo = ref<'saas' | 'detailing' | 'arch' | 'bistro'>('saas')

const demoOptions = [
  { value: 'saas', label: 'SaaS · NovaAI' },
  { value: 'detailing', label: 'Авто · GARAGE 77' },
  { value: 'arch', label: 'Архитектура · ФОРМА' },
  { value: 'bistro', label: 'Бистро · Solyanka' },
]

// 1. SaaS billing
const saasBilling = ref<'month' | 'year'>('month')
const saasBillingOptions = [
  { value: 'month', label: 'Месяц' },
  { value: 'year', label: 'Год −20%' },
]

// 2. Detailing calculator
const carClass = ref<'sedan' | 'suv' | 'offroad'>('sedan')
const carClassOptions = [
  { value: 'sedan', label: 'Седан' },
  { value: 'suv', label: 'Кроссовер' },
  { value: 'offroad', label: 'Внедорожник' },
]
const carMultiplier = computed(() => (carClass.value === 'sedan' ? 1 : carClass.value === 'suv' ? 1.2 : 1.4))
function fmtPrice(base: number) {
  const val = Math.round((base * carMultiplier.value) / 500) * 500
  return `${val.toLocaleString('ru-RU')} ₽`
}

// 3. Architecture studio index
const archProjects = [
  {
    id: '01',
    name: 'Вилла в Переделкино',
    area: '380 м²',
    year: '2026',
    place: 'Московская область',
    img: 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=85',
  },
  {
    id: '02',
    name: 'Бетонный павильон на рельефе',
    area: '210 м²',
    year: '2025',
    place: 'Карелия',
    img: 'https://images.unsplash.com/photo-1622396481322-3b83d186701b?auto=format&fit=crop&w=1200&q=85',
  },
  {
    id: '03',
    name: 'Лофт-офис на Яузе',
    area: '640 м²',
    year: '2026',
    place: 'Москва',
    img: 'https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1200&q=85',
  },
]
const selectedArchId = ref('01')
const activeArch = computed(() => archProjects.find((p) => p.id === selectedArchId.value) || archProjects[0])

// 4. Bistro menu
const bistroTab = ref<'pasta' | 'antipasti'>('pasta')
const bistroTabs = [
  { value: 'pasta', label: 'Паста и печь' },
  { value: 'antipasti', label: 'Закуски' },
]

const promptMeta: Record<string, { prompt: string }> = {
  saas: { prompt: 'Центрированный продуктовый SaaS-лендинг с дашбордом и переключением тарифа' },
  detailing: { prompt: 'Full-bleed лендинг детейлинг-студии с расчётом цены поверх фото' },
  arch: { prompt: 'Швейцарский редакционный сайт архитектурного бюро с индексом объектов' },
  bistro: { prompt: 'Журнальный гастро-сайт бистро с фото-коллажем и вкладками меню' },
}
</script>

<template>
  <div>
    <!-- Top Controls -->
    <div class="mb-4 flex flex-wrap items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <span class="font-mono-accent text-xs uppercase tracking-wider text-indigo-300">
          4 разных стиля и архитектуры
        </span>
        <span class="hidden h-3 w-px bg-white/15 sm:inline-block" />
        <span class="hidden text-xs text-zinc-400 sm:inline">
          Разные сетки, типографика и интерактив в каждом примере
        </span>
      </div>
      <RubberSegment v-model="activeDemo" :options="demoOptions" accent-color="#6366f1" />
    </div>

    <!-- Browser Frame -->
    <div class="overflow-hidden rounded-2xl border border-white/[0.1] bg-[#0c0d12] shadow-[0_30px_100px_rgba(0,0,0,0.85)]">
      <!-- Browser Chrome -->
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-white/[0.07] bg-white/[0.02] px-4 py-3">
        <div class="flex items-center gap-1.5">
          <span class="h-2.5 w-2.5 rounded-full bg-zinc-700" />
          <span class="h-2.5 w-2.5 rounded-full bg-zinc-700" />
          <span class="h-2.5 w-2.5 rounded-full bg-zinc-700" />
        </div>
        <div class="flex max-w-xl flex-1 items-center justify-center gap-2 rounded-lg border border-white/[0.08] bg-black/40 px-3 py-1 text-[11px] text-zinc-300">
          <Sparkles class="h-3 w-3 shrink-0 text-indigo-400" />
          <span class="truncate">«{{ promptMeta[activeDemo].prompt }}»</span>
        </div>
        <router-link
          to="/dashboard"
          class="hidden items-center gap-1 text-xs font-medium text-indigo-300 transition hover:text-indigo-200 md:inline-flex"
        >
          Создать похожий
          <ArrowRight class="h-3.5 w-3.5" />
        </router-link>
      </div>

      <!-- DEMO 1: CENTERED PRODUCT SAAS (Linear / Vercel layout) -->
      <div v-if="activeDemo === 'saas'" class="bg-[#07090F] p-6 text-[#F8FAFC] sm:p-10">
        <div class="flex items-center justify-between border-b border-white/10 pb-4">
          <div class="flex items-center gap-2 text-base font-bold tracking-tight">
            <span class="h-2.5 w-2.5 rounded-sm bg-indigo-500" />
            NovaAI Analytics
          </div>
          <div class="flex items-center gap-4">
            <RubberSegment v-model="saasBilling" :options="saasBillingOptions" accent-color="#6366f1" size="sm" />
            <span class="hidden rounded-lg bg-white px-3.5 py-1.5 text-xs font-semibold text-zinc-950 sm:inline-block">
              {{ saasBilling === 'month' ? '4 900 ₽/мес' : '3 920 ₽/мес' }}
            </span>
          </div>
        </div>

        <div class="mx-auto mt-8 max-w-2xl text-center">
          <h3 class="text-3xl font-bold leading-tight tracking-tight sm:text-4xl">
            Вся воронка выручки и ROMI в одном живом окне
          </h3>
          <p class="mt-3 text-sm text-zinc-400">
            Подключайте CRM и рекламные каналы за 5 минут — без аналитиков и ручных выгрузок.
          </p>
        </div>

        <div class="mt-7 rounded-2xl border border-white/10 bg-[#0E121E] p-5">
          <div class="grid gap-3 sm:grid-cols-4">
            <div class="rounded-xl border border-white/[0.06] bg-black/30 p-3.5">
              <div class="text-[11px] text-zinc-500">Выручка MRR</div>
              <div class="font-mono-accent mt-1 text-xl font-bold text-white">4.82 млн ₽</div>
              <div class="mt-0.5 text-[11px] text-emerald-400">+24% за мес</div>
            </div>
            <div class="rounded-xl border border-white/[0.06] bg-black/30 p-3.5">
              <div class="text-[11px] text-zinc-500">Конверсия</div>
              <div class="font-mono-accent mt-1 text-xl font-bold text-white">4.8%</div>
              <div class="mt-0.5 text-[11px] text-indigo-400">Топ-5% ниши</div>
            </div>
            <div class="rounded-xl border border-white/[0.06] bg-black/30 p-3.5">
              <div class="text-[11px] text-zinc-500">LTV / CAC</div>
              <div class="font-mono-accent mt-1 text-xl font-bold text-white">4.2x</div>
              <div class="mt-0.5 text-[11px] text-zinc-400">Окупаемость 2.1 мес</div>
            </div>
            <div class="rounded-xl border border-white/[0.06] bg-black/30 p-3.5">
              <div class="text-[11px] text-zinc-500">SLA аптайм</div>
              <div class="font-mono-accent mt-1 text-xl font-bold text-cyan-400">99.98%</div>
              <div class="mt-0.5 text-[11px] text-zinc-400">3 дата-центра</div>
            </div>
          </div>

          <div class="mt-4 grid h-24 grid-cols-12 items-end gap-1.5 border-t border-white/[0.06] pt-4">
            <div class="h-[30%] rounded-t bg-zinc-800" />
            <div class="h-[42%] rounded-t bg-zinc-800" />
            <div class="h-[38%] rounded-t bg-zinc-700" />
            <div class="h-[55%] rounded-t bg-zinc-700" />
            <div class="h-[49%] rounded-t bg-indigo-500/40" />
            <div class="h-[64%] rounded-t bg-indigo-500/50" />
            <div class="h-[60%] rounded-t bg-indigo-500/60" />
            <div class="h-[72%] rounded-t bg-indigo-500/75" />
            <div class="h-[78%] rounded-t bg-indigo-500/85" />
            <div class="h-[85%] rounded-t bg-indigo-500" />
            <div class="h-[92%] rounded-t bg-cyan-400/80" />
            <div class="h-[100%] rounded-t bg-cyan-400" />
          </div>
        </div>
      </div>

      <!-- DEMO 2: FULL-BLEED OVERLAY HERO (GARAGE 77 Detailing) -->
      <div v-else-if="activeDemo === 'detailing'" class="relative min-h-[410px] overflow-hidden bg-[#09090B] text-white">
        <img
          src="https://images.unsplash.com/photo-1705563666935-4d0a72709948?auto=format&fit=crop&w=1400&q=85"
          alt="Спорткар в тёмной студии детейлинга"
          class="absolute inset-0 h-full w-full object-cover object-center opacity-55"
        />
        <div
          class="absolute inset-0"
          style="background: linear-gradient(90deg, rgba(9,9,11,0.92) 0%, rgba(9,9,11,0.55) 55%, rgba(9,9,11,0.86) 100%);"
        />

        <div class="relative z-10 flex min-h-[410px] flex-col justify-between p-6 sm:p-10">
          <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="font-mono-accent text-lg font-extrabold tracking-widest">GARAGE 77</div>
            <RubberSegment v-model="carClass" :options="carClassOptions" accent-color="#F97316" size="sm" />
          </div>

          <div class="mt-8 grid items-end gap-6 md:grid-cols-12">
            <div class="md:col-span-7">
              <div class="font-mono-accent text-xs uppercase tracking-widest text-orange-400">
                Полиуретан XPEL · Керамика 9H
              </div>
              <h3 class="mt-2 text-3xl font-extrabold uppercase leading-[0.98] sm:text-5xl">
                Глубокий блеск и защита кузова на 5 лет
              </h3>
            </div>

            <div class="rounded-xl border border-white/15 bg-black/75 p-4 backdrop-blur-md md:col-span-5">
              <div class="mb-2 font-mono-accent text-[11px] uppercase text-orange-400">
                Расчёт по классу авто
              </div>
              <div class="divide-y divide-white/10 text-xs sm:text-sm">
                <div class="flex justify-between py-2">
                  <span class="text-zinc-300">Полировка 2 фазы</span>
                  <b class="font-mono-accent text-orange-400">{{ fmtPrice(18000) }}</b>
                </div>
                <div class="flex justify-between py-2">
                  <span class="text-zinc-300">Керамика 9H (2 слоя)</span>
                  <b class="font-mono-accent text-orange-400">{{ fmtPrice(24000) }}</b>
                </div>
                <div class="flex justify-between py-2">
                  <span class="text-zinc-300">Зона риска плёнкой</span>
                  <b class="font-mono-accent text-orange-400">{{ fmtPrice(65000) }}</b>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 3: SWISS BRUTALIST INDEX (Architecture Bureau) -->
      <div v-else-if="activeDemo === 'arch'" class="bg-[#111317] p-6 text-[#EAE7DF] sm:p-10">
        <div class="flex items-center justify-between border-b border-white/20 pb-3 font-mono-accent text-xs uppercase tracking-widest">
          <span class="font-bold text-white">ФОРМА БЮРО</span>
          <span class="hidden text-zinc-400 sm:inline">АРХИТЕКТУРА И ЧАСТНЫЕ ДОМА</span>
          <span class="text-zinc-300">МОСКВА</span>
        </div>

        <div class="mt-6 grid gap-6 md:grid-cols-12">
          <div class="flex flex-col justify-between md:col-span-7">
            <div class="flex items-baseline gap-4">
              <span class="font-mono-accent text-5xl font-bold text-indigo-400 sm:text-6xl">{{ activeArch.id }}</span>
              <h3 class="text-2xl font-bold leading-tight sm:text-3xl">
                {{ activeArch.name }}
              </h3>
            </div>

            <div class="mt-6 border-t border-white/15">
              <button
                v-for="proj in archProjects"
                :key="proj.id"
                type="button"
                @click="selectedArchId = proj.id"
                class="flex w-full items-center justify-between border-b border-white/10 py-3.5 text-left text-sm transition"
                :class="selectedArchId === proj.id ? 'bg-white text-zinc-950 px-3 font-semibold' : 'text-zinc-300 hover:bg-white/[0.04] px-1'"
              >
                <span>
                  <span class="font-mono-accent mr-3 text-xs opacity-60">{{ proj.id }}</span>
                  {{ proj.name }}
                </span>
                <span class="font-mono-accent text-xs">{{ proj.area }} · {{ proj.year }}</span>
              </button>
            </div>
          </div>

          <div class="md:col-span-5">
            <div class="border border-white/15 bg-[#181B22] p-3">
              <img
                :src="activeArch.img"
                :alt="activeArch.name"
                class="h-56 w-full object-cover sm:h-64"
              />
              <div class="mt-3 flex items-center justify-between font-mono-accent text-xs text-zinc-400">
                <span>{{ activeArch.place }}</span>
                <span class="inline-flex items-center gap-1 text-indigo-300">Чертежи <ArrowUpRight class="h-3.5 w-3.5" /></span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 4: 3-COLUMN MAGAZINE BISTRO (Solyanka Bistro) -->
      <div v-else class="bg-[#13100E] p-6 text-[#F5EDE0] sm:p-10">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-[#F5EDE0]/15 pb-4">
          <div class="flex items-center gap-3">
            <span class="font-mono-accent text-lg font-bold">Solyanka Bistro</span>
            <span class="hidden items-center gap-1 text-xs text-[#E88A66] sm:inline-flex">
              <MapPin class="h-3.5 w-3.5" /> ул. Солянка, 12
            </span>
          </div>
          <RubberSegment v-model="bistroTab" :options="bistroTabs" accent-color="#D96B43" size="sm" />
        </div>

        <h3 class="mt-6 text-2xl font-bold leading-tight sm:text-3xl">
          Свежая паста, дровяная печь и сезонное меню
        </h3>

        <div class="mt-6 grid gap-4 md:grid-cols-12">
          <div class="md:col-span-4">
            <img
              src="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=900&q=85"
              alt="Подача блюда в бистро"
              class="h-56 w-full rounded-xl border border-[#F5EDE0]/15 object-cover"
            />
          </div>
          <div class="md:col-span-3">
            <img
              src="https://images.unsplash.com/photo-1663530761401-15eefb544889?auto=format&fit=crop&w=800&q=85"
              alt="Работа шеф-повара"
              class="h-56 w-full rounded-xl border border-[#F5EDE0]/15 object-cover"
            />
          </div>
          <div class="rounded-xl border border-[#F5EDE0]/12 bg-[#1B1613] p-4 md:col-span-5">
            <div v-if="bistroTab === 'pasta'" class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Тальолини с трюфелем</div><div class="text-xs text-[#F5EDE0]/55">Пармезан 24 мес</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">1 190 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Фокачча из печи</div><div class="text-xs text-[#F5EDE0]/55">Розмарин и морская соль</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">420 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Лосось на гриле</div><div class="text-xs text-[#F5EDE0]/55">Цитрусовый соус</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">1 490 ₽</span>
              </div>
            </div>
            <div v-else class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Тартар из говядины</div><div class="text-xs text-[#F5EDE0]/55">Трюфельный айоли</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">890 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Буррата с перцем</div><div class="text-xs text-[#F5EDE0]/55">Базилик и кедровые орехи</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">960 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Крудо из окуня</div><div class="text-xs text-[#F5EDE0]/55">Юдзу и чили</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">940 ₽</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
