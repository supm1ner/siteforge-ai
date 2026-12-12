<script setup lang="ts">
import { computed, ref } from 'vue'
import { ArrowRight, MapPin, Sparkles } from 'lucide-vue-next'
import RubberSegment from '@/components/effects/RubberSegment.vue'

const activeDemo = ref<'saas' | 'detailing' | 'parkour' | 'bistro'>('saas')

const demoOptions = [
  { value: 'saas', label: 'SaaS · NovaAI' },
  { value: 'detailing', label: 'Авто · GARAGE 77' },
  { value: 'parkour', label: 'Спорт · URBAN JUMP' },
  { value: 'bistro', label: 'Бистро · Solyanka' },
]

// SaaS billing toggle
const saasBilling = ref<'month' | 'year'>('month')
const saasBillingOptions = [
  { value: 'month', label: 'Месяц' },
  { value: 'year', label: 'Год −20%' },
]

// Detailing calculator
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

// Parkour zones
const parkourZone = ref<'parkour' | 'trampoline' | 'acro'>('parkour')
const parkourZones = [
  { id: 'parkour' as const, title: 'Паркур-трасса', area: '420 м²', desc: 'Бетонные боксы, турники и модули для связок любой сложности.' },
  { id: 'trampoline' as const, title: 'Акро-батуты', area: '180 м²', desc: 'Олимпийские сетки с поролоновой ямой для безопасного изучения сальто.' },
  { id: 'acro' as const, title: 'Ковёр и растяжка', area: '150 м²', desc: 'Пружинящее покрытие для флипов, разминки и ОФП под контролем тренера.' },
]
const activeParkourZone = computed(() => parkourZones.find((z) => z.id === parkourZone.value) || parkourZones[0])

// Bistro menu tabs
const bistroTab = ref<'pasta' | 'antipasti'>('pasta')
const bistroTabs = [
  { value: 'pasta', label: 'Паста и печь' },
  { value: 'antipasti', label: 'Закуски' },
]

const promptMeta: Record<string, { prompt: string; domain: string }> = {
  saas: {
    prompt: 'B2B SaaS-платформа сквозной аналитики и учёта остатков с тарифами',
    domain: 'nova-ai.siteforge.ru',
  },
  detailing: {
    prompt: 'Тёмная студия детейлинга GARAGE 77 с калькулятором по классу кузова',
    domain: 'garage77.siteforge.ru',
  },
  parkour: {
    prompt: 'Школа паркура URBAN JUMP в стиле дерзкого брутализма с зонами зала',
    domain: 'urbanjump.siteforge.ru',
  },
  bistro: {
    prompt: 'Итальянское бистро Solyanka с авторской подачей и вечерним меню',
    domain: 'solyanka.siteforge.ru',
  },
}
</script>

<template>
  <div>
    <!-- Top Controls -->
    <div class="mb-4 flex flex-wrap items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <span class="font-mono-accent text-xs uppercase tracking-wider text-indigo-300">
          Реальные примеры ИИ-сборки
        </span>
        <span class="hidden h-3 w-px bg-white/15 sm:inline-block" />
        <span class="hidden text-xs text-zinc-400 sm:inline">
          Переключайте проекты и тестируйте интерактив прямо в макете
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

      <!-- DEMO 1: SAAS NOVAAI -->
      <div v-if="activeDemo === 'saas'" class="bg-[#07090F] p-6 text-[#F8FAFC] sm:p-10">
        <div class="flex items-center justify-between border-b border-white/10 pb-4">
          <div class="flex items-center gap-2 text-lg font-bold tracking-tight">
            <span class="h-3 w-3 rounded-sm bg-indigo-500" />
            NovaAI
          </div>
          <RubberSegment
            v-model="saasBilling"
            :options="saasBillingOptions"
            accent-color="#6366f1"
            size="sm"
          />
        </div>

        <div class="mt-8 grid items-center gap-8 md:grid-cols-12">
          <div class="md:col-span-6">
            <div class="font-mono-accent text-xs uppercase tracking-wider text-indigo-400">
              Сквозная аналитика для SaaS и e-commerce
            </div>
            <h3 class="mt-3 text-3xl font-bold leading-tight tracking-tight sm:text-4xl">
              Управляйте ростом выручки на одном экране
            </h3>
            <p class="mt-4 text-sm leading-relaxed text-zinc-400">
              Подключаем CRM, рекламные кабинеты и эквайринг за 5 минут. Сервис автоматически считает ROMI, LTV и предупреждает о просадке конверсии.
            </p>
            <div class="mt-6 flex flex-wrap items-center gap-4">
              <span class="rounded-lg bg-indigo-600 px-5 py-2.5 text-xs font-bold text-white">
                Попробовать 14 дней
              </span>
              <span class="font-mono-accent text-base font-bold text-white">
                {{ saasBilling === 'month' ? '4 900 ₽ / мес' : '3 920 ₽ / мес' }}
              </span>
            </div>
          </div>

          <div class="rounded-xl border border-white/10 bg-[#111624] p-5 md:col-span-6">
            <div class="mb-4 flex items-center justify-between text-xs text-zinc-400">
              <span>Динамика MRR по когортам</span>
              <span class="font-mono-accent text-cyan-400">+38% за квартал</span>
            </div>
            <div class="grid h-32 grid-cols-6 items-end gap-2.5 border-b border-white/10 pb-3 pt-4">
              <div class="h-[42%] rounded-t bg-zinc-700" />
              <div class="h-[58%] rounded-t bg-zinc-700" />
              <div class="h-[51%] rounded-t bg-zinc-600" />
              <div class="h-[76%] rounded-t bg-indigo-500/60" />
              <div class="h-[88%] rounded-t bg-indigo-500/80" />
              <div class="h-[100%] rounded-t bg-indigo-500" />
            </div>
            <div class="mt-4 grid grid-cols-3 gap-3 text-xs">
              <div class="rounded-lg bg-black/30 p-3">
                <div class="text-zinc-500">Конверсия</div>
                <div class="font-mono-accent mt-1 text-base font-bold">4.8%</div>
              </div>
              <div class="rounded-lg bg-black/30 p-3">
                <div class="text-zinc-500">LTV / CAC</div>
                <div class="font-mono-accent mt-1 text-base font-bold">4.2x</div>
              </div>
              <div class="rounded-lg bg-black/30 p-3">
                <div class="text-zinc-500">SLA</div>
                <div class="font-mono-accent mt-1 text-base font-bold text-cyan-400">99.98%</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 2: AUTO DETAILING GARAGE 77 -->
      <div v-else-if="activeDemo === 'detailing'" class="bg-[#09090B] p-6 text-[#FAFAFA] sm:p-10">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-white/15 pb-4">
          <div class="font-mono-accent text-lg font-bold tracking-wider">GARAGE 77</div>
          <RubberSegment
            v-model="carClass"
            :options="carClassOptions"
            accent-color="#F97316"
            size="sm"
          />
        </div>

        <div class="mt-8 grid items-center gap-8 md:grid-cols-12">
          <div class="md:col-span-6 space-y-4">
            <div class="font-mono-accent text-xs uppercase tracking-widest text-orange-400">
              Детейлинг и полиуретан · Москва
            </div>
            <h3 class="text-3xl font-extrabold uppercase leading-[1.02] tracking-tight sm:text-4xl">
              Возвращаем глубокий блеск и защищаем кузов на годы
            </h3>
            <div class="divide-y divide-white/10 border-y border-white/10 text-sm">
              <div class="flex items-center justify-between py-2.5">
                <span class="text-zinc-300">Восстановительная полировка 2 фазы</span>
                <span class="font-mono-accent font-bold text-orange-400">{{ fmtPrice(18000) }}</span>
              </div>
              <div class="flex items-center justify-between py-2.5">
                <span class="text-zinc-300">Керамическое покрытие 9H (2 слоя)</span>
                <span class="font-mono-accent font-bold text-orange-400">{{ fmtPrice(24000) }}</span>
              </div>
              <div class="flex items-center justify-between py-2.5">
                <span class="text-zinc-300">Зона риска полиуретаном XPEL</span>
                <span class="font-mono-accent font-bold text-orange-400">{{ fmtPrice(65000) }}</span>
              </div>
            </div>
          </div>

          <div class="md:col-span-6">
            <div class="overflow-hidden rounded-xl border border-white/15 bg-[#151519]">
              <img
                src="https://images.unsplash.com/photo-1705563666935-4d0a72709948?auto=format&fit=crop&w=1200&q=85"
                alt="Автомобиль в тёмной студии детейлинга"
                class="h-60 w-full object-cover sm:h-72"
              />
              <div class="flex items-center justify-between px-4 py-3 text-xs text-zinc-400">
                <span>Гарантия по договору до 5 лет</span>
                <span class="font-mono-accent text-orange-400">Фотоотчёт в Telegram</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 3: PARKOUR CLUB URBAN JUMP -->
      <div v-else-if="activeDemo === 'parkour'" class="bg-[#0A0A0C] p-6 text-[#F5F5F7] sm:p-10">
        <div class="flex items-center justify-between border-b border-white/15 pb-4">
          <div class="font-mono-accent text-lg font-extrabold tracking-tight">URBAN JUMP</div>
          <span class="rounded bg-[#b8f229] px-3.5 py-1.5 text-xs font-bold uppercase text-black">
            Пробная · 0 ₽
          </span>
        </div>

        <div class="mt-8 grid items-center gap-8 md:grid-cols-12">
          <div class="md:col-span-6 space-y-4">
            <div class="font-mono-accent text-xs uppercase tracking-widest text-[#b8f229]">
              Паркур и фриран для детей и взрослых
            </div>
            <h3 class="text-3xl font-extrabold uppercase leading-[0.98] sm:text-4xl">
              Прыгай выше, приземляйся безопасно
            </h3>
            <div class="flex flex-wrap gap-2 pt-1">
              <button
                v-for="z in parkourZones"
                :key="z.id"
                type="button"
                @click="parkourZone = z.id"
                class="rounded border px-3 py-1.5 text-xs font-semibold transition"
                :class="
                  parkourZone === z.id
                    ? 'border-[#b8f229] bg-[#b8f229] text-black'
                    : 'border-white/15 bg-white/[0.03] text-zinc-300 hover:border-white/30'
                "
              >
                {{ z.title }}
              </button>
            </div>
            <div class="rounded-lg border border-white/10 bg-[#141418] p-4">
              <div class="flex items-center justify-between text-xs">
                <span class="font-bold text-white">{{ activeParkourZone.title }}</span>
                <span class="font-mono-accent text-[#b8f229]">{{ activeParkourZone.area }}</span>
              </div>
              <p class="mt-1.5 text-xs leading-relaxed text-zinc-400">{{ activeParkourZone.desc }}</p>
            </div>
          </div>

          <div class="md:col-span-6">
            <img
              src="https://images.unsplash.com/photo-1555131672-5fc5c9dec8dc?auto=format&fit=crop&w=1200&q=85"
              alt="Атлет в паркур-прыжке"
              class="h-64 w-full rounded border border-white/15 object-cover sm:h-80"
            />
          </div>
        </div>
      </div>

      <!-- DEMO 4: BISTRO SOLYANKA -->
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

        <div class="mt-8 grid items-center gap-8 md:grid-cols-12">
          <div class="md:col-span-5">
            <img
              src="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=1000&q=85"
              alt="Авторская подача блюда"
              class="h-64 w-full rounded-xl border border-[#F5EDE0]/15 object-cover sm:h-72"
            />
          </div>

          <div class="md:col-span-7 space-y-4">
            <h3 class="text-2xl font-bold leading-tight sm:text-3xl">
              Свежая паста, дровяная печь и сезонное меню
            </h3>
            <div v-if="bistroTab === 'pasta'" class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Тальолини с чёрным трюфелем</div><div class="text-xs text-[#F5EDE0]/55">Сливочный соус, выдержанный пармезан</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">1 190 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Фокачча из печи с розмарином</div><div class="text-xs text-[#F5EDE0]/55">Собственная закваска, оливковое масло</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">420 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Лосось с печёными овощами</div><div class="text-xs text-[#F5EDE0]/55">Цитрусовый глянцевый соус</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">1 490 ₽</span>
              </div>
            </div>
            <div v-else class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Тартар из говядины</div><div class="text-xs text-[#F5EDE0]/55">Трюфельный айоли, хрустящий багет</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">890 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Буррата с печёным перцем</div><div class="text-xs text-[#F5EDE0]/55">Базиликовое масло, кедровые орехи</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">960 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-2.5">
                <div><div class="font-semibold">Крудо из морского окуня</div><div class="text-xs text-[#F5EDE0]/55">Юдзу, зелёный чили, фенхель</div></div>
                <span class="font-mono-accent font-bold text-[#E88A66]">940 ₽</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
