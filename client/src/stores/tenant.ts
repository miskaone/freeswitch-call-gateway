import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import { setTenantKey, clearTenantKey } from '../api/client';

export const useTenantStore = defineStore('tenant', () => {
  const apiKey = ref<string>('');
  const isConnected = computed(() => apiKey.value.length > 0);

  function connect(key: string) {
    apiKey.value = key;
    setTenantKey(key);
    localStorage.setItem('tenantApiKey', key);
  }

  function disconnect() {
    apiKey.value = '';
    clearTenantKey();
    localStorage.removeItem('tenantApiKey');
  }

  function loadFromStorage() {
    const stored = localStorage.getItem('tenantApiKey');
    if (stored) {
      connect(stored);
    }
  }

  return {
    apiKey,
    isConnected,
    connect,
    disconnect,
    loadFromStorage,
  };
});
