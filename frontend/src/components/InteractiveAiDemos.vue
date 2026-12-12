<script setup lang="ts">
import { computed, ref } from 'vue'
import { ArrowUpRight, Clock, MapPin, Sparkles } from 'lucide-vue-next'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import SlideCommit from '@/components/effects/SlideCommit.vue'

const activeDemo = ref<'saas' | 'coffee' | 'arch' | 'school'>('saas')

const demoOptions = [
  { value: 'saas', label: 'SaaS-сервис' },
  { value: 'coffee', label: 'Кофейня' },
  { value: 'arch', label: 'Арх-бюро' },
  { value: 'school', label: 'Онлайн-курс' },
]

const cafeTab = ref<'coffee' | 'pastry'>('coffee')
const cafeTabs = [
  { value: 'coffee', label: 'Кофе' },
  { value: 'pastry', label: 'Выпечка' },
]

const archProjects = [
  { id: '01', name: 'Дом в Переделкино', area: '340 м²', year: '2025', material: 'Клинкер и лиственница', note: 'Частная резиденция с панорамным остеклением' },
  { id: '02', name: 'Офис на Яузе', area: '620 м²', year: '2026', material: 'Бетон и матовое стекло', note: 'Реконструкция цеха 1928 года' },
  { id: '03', name: 'Павильон у воды', area: '95 м²', year: '2026', material: 'Термоясень и сталь', note: 'Автономный гостевой дом' },
]
const selectedArchId = ref('01')
const activeArch = computed(() => archProjects.find((p) => p.id === selectedArchId.value) || archProjects[0])

const saasBilling = ref<'month' | 'year'>('month')
const saasBillingOptions = [
  { value: 'month', label: 'Месяц' },
  { value: 'year', label: 'Год −20%' },
]

const promptMeta: Record<string, { prompt: string; domain: string }> = {
  coffee: {
    prompt: 'Сайт для кофейни на Покровке со светлым меню и ценами на выпечку',
    domain: 'pokrovka19.siteforge.ru',
  },
  arch: {
    prompt: 'Минималистичное портфолио архитектурного бюро со списком проектов',
    domain: 'sever-yug.siteforge.ru',
  },
  saas: {
    prompt: 'Лендинг сервиса складского учёта для малого бизнеса с тарифом',
    domain: 'skladpro.siteforge.ru',
  },
  school: {
    prompt: 'Страница интенсива по вёрстке с программой по неделям и записью',
    domain: 'shrift-lab.siteforge.ru',
  },
}

async function demoEnroll() {
  await new Promise((r) => setTimeout(r, 550))
}
</script>

<template>
  <div>
    <!-- Top Controls -->
    <div class="mb-4 flex flex-wrap items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <span class="font-mono-accent text-xs uppercase tracking-wider text-indigo-300">
          Примеры ИИ-сборки
        </span>
        <span class="hidden h-3 w-px bg-white/15 sm:inline-block" />
        <span class="hidden text-xs text-zinc-400 sm:inline">
          Переключайте ниши и нажимайте элементы внутри макета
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
        <div class="font-mono-accent hidden text-xs text-zinc-500 md:block">
          {{ promptMeta[activeDemo].domain }}
        </div>
      </div>

      <!-- DEMO 1: COFFEE SHOP (Dark Espresso Editorial) -->
      <div
        v-if="activeDemo === 'coffee'"
        class="bg-[#13100E] p-6 text-[#F5EDE0] sm:p-10"
      >
        <div class="flex items-center justify-between border-b border-[#F5EDE0]/15 pb-4">
          <div class="font-mono-accent text-xl font-bold tracking-tight">Покровка 19</div>
          <div class="hidden gap-6 text-xs font-medium uppercase tracking-wider text-[#F5EDE0]/65 sm:flex">
            <span>Меню</span>
            <span>Зерно</span>
            <span>Контакты</span>
          </div>
          <span class="rounded-full bg-[#D96B43] px-4 py-1.5 text-xs font-semibold text-white">
            Забронировать стол
          </span>
        </div>

        <div class="mt-8 grid items-start gap-8 md:grid-cols-12">
          <div class="md:col-span-6">
            <div class="flex items-center gap-4 text-xs font-medium text-[#E88A66]">
              <span class="inline-flex items-center gap-1"><Clock class="h-3.5 w-3.5" /> 08:00 – 22:00</span>
              <span class="inline-flex items-center gap-1"><MapPin class="h-3.5 w-3.5" /> Москва, Покровка, 19</span>
            </div>
            <h3 class="mt-4 text-3xl font-bold leading-[1.06] tracking-tight sm:text-4xl">
              Свежая обжарка и слоёная выпечка к 8 утра
            </h3>
            <p class="mt-4 text-sm leading-relaxed text-[#F5EDE0]/70">
              Варим фильтр на зерне класса спешелти из Эфиопии и Колумбии. Выпекаем круассаны на фермерском сливочном масле каждые два часа.
            </p>
            <div class="mt-6 flex flex-wrap gap-3">
              <div class="rounded-lg border border-[#F5EDE0]/12 bg-[#1D1815] px-4 py-2.5 text-xs">
                <div class="font-semibold">С собой −15%</div>
                <div class="text-[#F5EDE0]/60">В свою кружку весь день</div>
              </div>
              <div class="rounded-lg border border-[#F5EDE0]/12 bg-[#1D1815] px-4 py-2.5 text-xs">
                <div class="font-semibold">Wi-Fi и розетки</div>
                <div class="text-[#F5EDE0]/60">Тихий зал на втором этаже</div>
              </div>
            </div>
          </div>

          <div class="rounded-xl border border-[#F5EDE0]/12 bg-[#1B1613] p-5 md:col-span-6">
            <div class="mb-4 flex items-center justify-between">
              <span class="font-mono-accent text-xs uppercase tracking-wider text-[#F5EDE0]/55">Меню дня</span>
              <RubberSegment v-model="cafeTab" :options="cafeTabs" accent-color="#D96B43" size="sm" />
            </div>

            <div v-if="cafeTab === 'coffee'" class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Фильтр Эфиопия Гуджи</div>
                  <div class="text-xs text-[#F5EDE0]/55">Бергамот, персик, жасмин • 250 мл</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">270 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Флэт уайт на овсяном</div>
                  <div class="text-xs text-[#F5EDE0]/55">Двойной эспрессо Бразилия • 200 мл</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">310 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Пряный раф с кардамоном</div>
                  <div class="text-xs text-[#F5EDE0]/55">Сливки 11%, молотый кардамон • 300 мл</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">340 ₽</span>
              </div>
            </div>

            <div v-else class="divide-y divide-[#F5EDE0]/10 text-sm">
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Миндальный круассан</div>
                  <div class="text-xs text-[#F5EDE0]/55">Франжипан, лепестки миндаля</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">310 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Бриошь с фисташкой</div>
                  <div class="text-xs text-[#F5EDE0]/55">Заварной крем на иранской фисташке</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">340 ₽</span>
              </div>
              <div class="flex items-baseline justify-between py-3">
                <div>
                  <div class="font-semibold">Канеле с ромом и ванилью</div>
                  <div class="text-xs text-[#F5EDE0]/55">Карамельная корочка, нежный центр</div>
                </div>
                <span class="font-mono-accent text-base font-bold text-[#E88A66]">220 ₽</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 2: ARCHITECTURE STUDIO (Dark Slate Concrete) -->
      <div
        v-else-if="activeDemo === 'arch'"
        class="bg-[#111317] p-6 text-[#EAE7DF] sm:p-10"
      >
        <div class="flex items-center justify-between border-b border-white/15 pb-3 text-xs font-medium uppercase tracking-widest">
          <span class="font-mono-accent text-sm font-bold">БЮРО СЕВЕР-ЮГ</span>
          <span class="hidden text-zinc-400 sm:inline">МОСКВА / САНКТ-ПЕТЕРБУРГ</span>
          <span class="text-zinc-300">+7 (495) 810-24-11</span>
        </div>

        <div class="mt-7 grid gap-8 md:grid-cols-12">
          <div class="md:col-span-7">
            <h3 class="text-3xl font-extrabold leading-[1.04] tracking-tight sm:text-4xl">
              ЧАСТНЫЕ ДОМА И ОБЩЕСТВЕННЫЕ ПРОСТРАНСТВА
            </h3>
            <p class="mt-4 max-w-lg text-sm leading-relaxed text-zinc-400">
              Проектируем с нуля: геология участка, архитектура, рабочая документация и авторский надзор до сдачи ключей.
            </p>

            <div class="mt-6 border-t border-white/15">
              <button
                v-for="proj in archProjects"
                :key="proj.id"
                type="button"
                @click="selectedArchId = proj.id"
                class="flex w-full items-center justify-between border-b border-white/10 py-3 text-left text-sm transition"
                :class="selectedArchId === proj.id ? 'bg-indigo-500/20 px-3 text-white' : 'hover:bg-white/[0.04] px-1 text-zinc-300'"
              >
                <span class="font-medium">
                  <span class="font-mono-accent mr-3 text-xs opacity-60">{{ proj.id }}</span>
                  {{ proj.name }}
                </span>
                <span class="font-mono-accent text-xs">{{ proj.area }}</span>
              </button>
            </div>
          </div>

          <div class="flex flex-col justify-between border border-white/15 bg-[#181B22] p-6 md:col-span-5">
            <div>
              <div class="font-mono-accent flex items-center justify-between text-xs uppercase text-zinc-400">
                <span>ОБЪЕКТ {{ activeArch.id }}</span>
                <span>{{ activeArch.year }}</span>
              </div>
              <div class="mt-4 flex h-28 items-end justify-between border border-white/10 bg-[#21252F] p-4">
                <span class="text-xs font-medium uppercase text-zinc-200">{{ activeArch.material }}</span>
                <ArrowUpRight class="h-4 w-4 text-indigo-400" />
              </div>
              <h4 class="mt-5 text-2xl font-bold">{{ activeArch.name }}</h4>
              <p class="mt-1 text-sm text-zinc-400">{{ activeArch.note }}</p>
            </div>
            <div class="mt-6 flex items-center justify-between border-t border-white/10 pt-4 text-xs font-semibold">
              <span>Площадь: {{ activeArch.area }}</span>
              <span class="text-indigo-400 underline">Смотреть чертежи</span>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 3: B2B SAAS -->
      <div
        v-else-if="activeDemo === 'saas'"
        class="bg-[#0F1115] p-6 text-[#F4F5F7] sm:p-10"
      >
        <div class="flex items-center justify-between border-b border-white/10 pb-4">
          <div class="flex items-center gap-2 text-lg font-bold">
            <span class="h-3 w-3 rounded-sm bg-indigo-500" />
            СкладПро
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
              Учёт остатков для Wildberries, Ozon и розницы
            </div>
            <h3 class="mt-3 text-3xl font-bold leading-tight tracking-tight sm:text-4xl">
              Прекратите терять маржу из-за пустых полок и пересорта
            </h3>
            <p class="mt-4 text-sm leading-relaxed text-zinc-400">
              Сервис сверяет остатки по складам каждые 5 минут, сам формирует заказ поставщику и предупреждает, когда товара осталось меньше чем на неделю.
            </p>
            <div class="mt-6 flex items-center gap-4">
              <span class="rounded-lg bg-indigo-600 px-5 py-2.5 text-xs font-bold text-white">
                Попробовать 14 дней
              </span>
              <span class="font-mono-accent text-base font-bold text-white">
                {{ saasBilling === 'month' ? '4 900 ₽ / мес' : '3 920 ₽ / мес' }}
              </span>
            </div>
          </div>

          <div class="rounded-xl border border-white/10 bg-[#161920] p-5 md:col-span-6">
            <div class="mb-4 flex items-center justify-between text-xs text-zinc-400">
              <span>Оборачиваемость по складам</span>
              <span class="font-mono-accent text-cyan-400">+24% за квартал</span>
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
                <div class="text-zinc-500">Позиций SKU</div>
                <div class="font-mono-accent mt-1 text-base font-bold">14 280</div>
              </div>
              <div class="rounded-lg bg-black/30 p-3">
                <div class="text-zinc-500">Заказов/день</div>
                <div class="font-mono-accent mt-1 text-base font-bold">840</div>
              </div>
              <div class="rounded-lg bg-black/30 p-3">
                <div class="text-zinc-500">Синхронизация</div>
                <div class="font-mono-accent mt-1 text-base font-bold text-cyan-400">5 мин</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- DEMO 4: COURSE / SCHOOL -->
      <div
        v-else
        class="bg-[#0B1B15] p-6 text-[#F1E9D6] sm:p-10"
      >
        <div class="flex items-center justify-between border-b border-[#F1E9D6]/15 pb-4">
          <div class="font-mono-accent text-xl font-bold">Школа «Шрифт»</div>
          <span class="font-mono-accent text-xs text-emerald-300">СТАРТ 18 МАЯ • 14 МЕСТ</span>
        </div>

        <div class="mt-8 grid items-center gap-8 md:grid-cols-12">
          <div class="md:col-span-6">
            <h3 class="text-3xl font-bold leading-[1.08] sm:text-4xl">
              Типографика и журнальная вёрстка для веба
            </h3>
            <p class="mt-4 text-sm leading-relaxed text-[#F1E9D6]/75">
              Восемь недель практики с арт-директорами. Научитесь работать со шрифтовыми парами, сетками и ритмом страницы.
            </p>
            <div class="mt-6 max-w-sm">
              <SlideCommit
                label="Проведите для записи на курс"
                loading-label="Бронируем место..."
                success-label="Вы в списке потока!"
                accent-color="#10b981"
                :on-commit="demoEnroll"
                :auto-reset-ms="2400"
              />
            </div>
          </div>

          <div class="space-y-3 md:col-span-6">
            <div class="rounded-xl border border-[#F1E9D6]/15 bg-[#122920] p-4">
              <div class="font-mono-accent text-xs text-emerald-300">НЕДЕЛИ 1–3</div>
              <div class="mt-1 font-semibold">Модульная сетка и ритм</div>
              <div class="mt-1 text-xs text-[#F1E9D6]/65">Ломаем симметрию, работаем с полями и контрастом масштаба.</div>
            </div>
            <div class="rounded-xl border border-[#F1E9D6]/15 bg-[#122920] p-4">
              <div class="font-mono-accent text-xs text-emerald-300">НЕДЕЛИ 4–6</div>
              <div class="mt-1 font-semibold">Кириллическая типографика</div>
              <div class="mt-1 text-xs text-[#F1E9D6]/65">Подбор шрифтовых пар, настройка трекинга и интерлиньяжа.</div>
            </div>
            <div class="rounded-xl border border-[#F1E9D6]/15 bg-[#122920] p-4">
              <div class="font-mono-accent text-xs text-emerald-300">НЕДЕЛИ 7–8</div>
              <div class="mt-1 font-semibold">Сборка финального проекта</div>
              <div class="mt-1 text-xs text-[#F1E9D6]/65">Разбор работ в прямом эфире и кейс в портфолио.</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
