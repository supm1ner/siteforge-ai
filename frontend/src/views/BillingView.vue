<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { Check, CheckCircle2 } from 'lucide-vue-next'
import { apiFetch } from '@/api/client'
import { useAuthStore } from '@/stores/auth'
import AuroraBackground from '@/components/effects/AuroraBackground.vue'
import SpotlightCard from '@/components/effects/SpotlightCard.vue'
import ShaderCard from '@/components/effects/ShaderCard.vue'
import RubberSegment from '@/components/effects/RubberSegment.vue'
import SlideCommit from '@/components/effects/SlideCommit.vue'
import SpecularButton from '@/components/effects/SpecularButton.vue'
import type { PaymentRecord, PlanConfig, UserProfile } from '@/types/site'

const paymentMethodOptions = [
  { value: 'sbp', label: 'СБП (QR)' },
  { value: 'bank_card', label: 'Карта РФ' },
]

const auth = useAuthStore()

const plans = ref<PlanConfig[]>([])
const payments = ref<PaymentRecord[]>([])
const yookassaConfigured = ref(false)
const paymentMethod = ref<'sbp' | 'bank_card'>('sbp')
const loadingPlan = ref<string | null>(null)
const pendingDemoPayment = ref<{ payment: PaymentRecord; sbp_qr_payload: string | null } | null>(null)
const message = ref('')
const error = ref('')

async function loadBilling() {
  const [plansRes, payRes] = await Promise.all([
    apiFetch<{ plans: PlanConfig[]; yookassa_configured: boolean }>('/billing/plans'),
    apiFetch<{ payments: PaymentRecord[] }>('/billing/payments'),
  ])
  plans.value = plansRes.plans
  yookassaConfigured.value = plansRes.yookassa_configured
  payments.value = payRes.payments
}

onMounted(loadBilling)

async function subscribe(planId: 'pro' | 'business') {
  if (loadingPlan.value) return
  error.value = ''
  message.value = ''
  loadingPlan.value = planId
  try {
    const res = await apiFetch<{
      payment: PaymentRecord
      mode: 'yookassa' | 'demo'
      sbp_qr_payload: string | null
    }>('/billing/checkout', {
      method: 'POST',
      body: JSON.stringify({ plan: planId, payment_method: paymentMethod.value }),
    })

    if (res.mode === 'yookassa' && res.payment.confirmation_url) {
      window.location.href = res.payment.confirmation_url
      return
    }
    pendingDemoPayment.value = { payment: res.payment, sbp_qr_payload: res.sbp_qr_payload }
    await loadBilling()
  } catch (err: any) {
    error.value = err.message
  } finally {
    loadingPlan.value = null
  }
}

async function confirmDemoPayment() {
  if (!pendingDemoPayment.value) return
  try {
    const res = await apiFetch<{ payment: PaymentRecord; user: UserProfile }>(
      `/billing/demo-confirm/${pendingDemoPayment.value.payment.id}`,
      { method: 'POST' },
    )
    auth.setUser(res.user)
    pendingDemoPayment.value = null
    message.value = `Подписка «${res.user.plan_name}» успешно активирована на 30 дней!`
    await loadBilling()
  } catch (err: any) {
    error.value = err.message
  }
}

async function cancelPlan() {
  if (!confirm('Отменить платную подписку и перейти на Free?')) return
  const res = await apiFetch<{ user: UserProfile }>('/billing/cancel', { method: 'POST' })
  auth.setUser(res.user)
  message.value = 'Подписка переведена на бесплатный тариф.'
}
</script>

<template>
  <div class="relative min-h-[calc(100vh-56px)] overflow-hidden bg-[#060608]">
    <div class="pointer-events-none absolute inset-x-0 top-0 h-[520px] [mask-image:linear-gradient(to_bottom,black_30%,transparent_100%)]">
      <div class="absolute inset-0 bg-hairline-grid [mask-image:radial-gradient(ellipse_at_top,black_20%,transparent_75%)]" />
      <AuroraBackground primary-color="#6366f1" secondary-color="#06b6d4" />
    </div>

  <div class="relative z-10 mx-auto max-w-6xl px-4 py-12 sm:px-6">
    <div class="mb-8 flex flex-col justify-between gap-4 md:flex-row md:items-end">
      <div>
        <div class="font-mono-accent text-xs uppercase tracking-widest text-indigo-400">Биллинг</div>
        <h1 class="mt-1 text-3xl font-semibold tracking-tight text-white sm:text-4xl">Подписка и оплата</h1>
        <p class="mt-1.5 text-sm text-zinc-400">
          Ежемесячный биллинг через ЮKassa и СБП
          <span v-if="!yookassaConfigured" class="font-mono-accent ml-2 rounded-full border border-amber-500/30 bg-amber-500/10 px-2.5 py-0.5 text-[11px] text-amber-300">
            Демо-касса
          </span>
        </p>
      </div>

      <RubberSegment
        v-model="paymentMethod"
        :options="paymentMethodOptions"
        accent-color="#6366f1"
      />
    </div>

    <div v-if="message" class="mb-6 flex items-center gap-2 rounded-xl border border-emerald-500/40 bg-emerald-500/10 px-4 py-3 text-sm text-emerald-300">
      <CheckCircle2 class="h-4 w-4" /> {{ message }}
    </div>
    <div v-if="error" class="mb-6 rounded-xl border border-rose-500/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-300">
      {{ error }}
    </div>

    <!-- Demo SBP / Card Checkout Box -->
    <SpotlightCard v-if="pendingDemoPayment" class="mb-8 rounded-2xl border border-indigo-500/50 bg-[#0c0d12]/90 p-6 backdrop-blur-xl">
      <div class="flex flex-col justify-between gap-6 md:flex-row md:items-center">
        <div>
          <div class="font-mono-accent text-xs uppercase tracking-wider text-indigo-300">
            ЮKassa Демо-касса • {{ pendingDemoPayment.payment.payment_method === 'sbp' ? 'СБП' : 'Банковская карта' }}
          </div>
          <h3 class="mt-1 text-xl font-semibold text-white">
            К оплате: <span class="font-mono-accent">{{ pendingDemoPayment.payment.amount_rub }} ₽</span> / мес
          </h3>
          <p class="font-mono-accent mt-1 text-xs text-zinc-400">
            ID платежа: {{ pendingDemoPayment.payment.external_id }}
          </p>
        </div>
        <div class="flex w-full flex-col gap-3 sm:w-80">
          <SlideCommit
            :label="`Проведите для оплаты ${pendingDemoPayment.payment.amount_rub} ₽`"
            loading-label="Проводим платёж..."
            success-label="Оплачено! Активируем тариф"
            accent-color="#10b981"
            :on-commit="confirmDemoPayment"
          />
          <button
            @click="pendingDemoPayment = null"
            class="rounded-full border border-white/10 px-4 py-2 text-xs text-zinc-300 hover:bg-white/[0.05]"
          >
            Отмена
          </button>
        </div>
      </div>
    </SpotlightCard>

    <!-- Plans -->
    <div class="grid gap-6 md:grid-cols-3">
      <component
        :is="plan.id === 'pro' ? ShaderCard : SpotlightCard"
        v-for="plan in plans"
        :key="plan.id"
        primary-color="#6366f1"
        secondary-color="#06b6d4"
        class="rounded-2xl border p-7"
        :class="
          auth.state.user?.plan === plan.id
            ? 'border-emerald-500/60 bg-emerald-950/15'
            : plan.id === 'pro'
              ? 'border-indigo-400/50 bg-[#0c0d12]'
              : 'border-white/[0.08] bg-white/[0.02]'
        "
      >
        <div class="flex h-full flex-col justify-between">
          <div>
            <div class="flex items-center justify-between">
              <h2 class="text-lg font-semibold text-white">{{ plan.name }}</h2>
              <span
                v-if="auth.state.user?.plan === plan.id"
                class="font-mono-accent rounded-full border border-emerald-400/30 bg-emerald-500/20 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-300"
              >
                Активен
              </span>
            </div>
            <p class="mt-2 text-xs text-zinc-400">{{ plan.description }}</p>
            <div class="mt-6 flex items-baseline gap-1.5 border-b border-white/[0.07] pb-5">
              <span class="font-mono-accent text-3xl font-bold text-white">{{ plan.price_rub }} ₽</span>
              <span class="text-xs text-zinc-500">/ мес</span>
            </div>
            <ul class="mt-6 space-y-2.5 text-sm text-zinc-300">
              <li v-for="(feat, i) in plan.features" :key="i" class="flex items-start gap-2.5">
                <Check class="mt-0.5 h-4 w-4 shrink-0 text-indigo-400" />
                <span>{{ feat }}</span>
              </li>
            </ul>
          </div>

          <div class="mt-8">
            <button
              v-if="auth.state.user?.plan === plan.id && plan.id !== 'free'"
              @click="cancelPlan"
              class="w-full rounded-full border border-white/15 py-2.5 text-xs font-semibold text-zinc-300 hover:bg-white/[0.05]"
            >
              Отменить подписку
            </button>
            <button
              v-else-if="plan.id !== 'free' && plan.id === 'pro'"
              @click="subscribe(plan.id as 'pro' | 'business')"
              :disabled="loadingPlan === plan.id"
              class="w-full rounded-full bg-white py-3 text-sm font-semibold text-zinc-950 transition hover:bg-zinc-200 disabled:opacity-50"
            >
              {{ loadingPlan === plan.id ? 'Создаю платёж...' : `Оплатить ${plan.price_rub} ₽` }}
            </button>
            <SpecularButton
              v-else-if="plan.id !== 'free'"
              accent-color="#6366f1"
              variant="glass"
              class="w-full"
              @click="subscribe(plan.id as 'pro' | 'business')"
            >
              {{ loadingPlan === plan.id ? 'Создаю платёж...' : `Оплатить ${plan.price_rub} ₽` }}
            </SpecularButton>
            <div v-else class="py-2.5 text-center text-xs text-zinc-500">Базовый тариф</div>
          </div>
        </div>
      </component>
    </div>

    <!-- Payment History -->
    <div v-if="payments.length" class="mt-12">
      <h3 class="mb-4 text-lg font-semibold text-white">История платежей</h3>
      <div class="overflow-hidden rounded-2xl border border-white/[0.08] bg-white/[0.02]">
        <table class="w-full text-left text-xs">
          <thead class="border-b border-white/[0.07] font-mono-accent text-[11px] uppercase text-zinc-500">
            <tr>
              <th class="px-5 py-3.5">Дата</th>
              <th class="px-5 py-3.5">Тариф</th>
              <th class="px-5 py-3.5">Способ</th>
              <th class="px-5 py-3.5">Сумма</th>
              <th class="px-5 py-3.5">Статус</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-white/[0.06] text-zinc-200">
            <tr v-for="p in payments" :key="p.id">
              <td class="px-5 py-3.5">{{ new Date(p.created_at).toLocaleString('ru-RU') }}</td>
              <td class="font-mono-accent px-5 py-3.5 uppercase">{{ p.plan }}</td>
              <td class="font-mono-accent px-5 py-3.5 uppercase">{{ p.payment_method }}</td>
              <td class="font-mono-accent px-5 py-3.5 font-semibold">{{ p.amount_rub }} ₽</td>
              <td class="px-5 py-3.5">
                <span
                  class="rounded-full px-2.5 py-0.5 text-[11px] font-semibold"
                  :class="
                    p.status === 'succeeded'
                      ? 'bg-emerald-500/15 text-emerald-300'
                      : 'bg-amber-500/15 text-amber-300'
                  "
                >
                  {{ p.status === 'succeeded' ? 'Оплачен' : 'Ожидает' }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
  </div>
</template>
