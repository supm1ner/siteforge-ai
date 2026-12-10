<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import Navbar from '@/components/Navbar.vue'

const route = useRoute()
const hideNavbar = computed(() => route.name === 'public-site' || route.name === 'editor')
const isLanding = computed(() => route.name === 'landing')
</script>

<template>
  <div class="min-h-screen bg-[#060608] text-slate-100">
    <Navbar v-if="!hideNavbar" />
    <div :class="!hideNavbar && !isLanding ? 'pt-14' : ''">
      <router-view />
    </div>
  </div>
</template>
