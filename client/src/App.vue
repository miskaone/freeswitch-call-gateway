<script setup lang="ts">
import { onMounted } from 'vue';
import { useTenantStore } from './stores/tenant';
import TenantHeader from './components/TenantHeader.vue';

const tenantStore = useTenantStore();

onMounted(() => {
  tenantStore.loadFromStorage();
});
</script>

<template>
  <div class="app">
    <TenantHeader />
    <main class="main-content">
      <router-view />
    </main>
  </div>
</template>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
  background: #0f172a;
  color: #f1f5f9;
  min-height: 100vh;
}

.app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
}
</style>
