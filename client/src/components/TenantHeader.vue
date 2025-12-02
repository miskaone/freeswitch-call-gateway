<script setup lang="ts">
import { ref } from 'vue';
import { useTenantStore } from '../stores/tenant';

const tenantStore = useTenantStore();
const keyInput = ref('');

function handleConnect() {
  if (keyInput.value.trim()) {
    tenantStore.connect(keyInput.value.trim());
    keyInput.value = '';
  }
}
</script>

<template>
  <header class="header">
    <div class="header-content">
      <h1 class="title">FreeSWITCH Call Gateway</h1>
      <div class="tenant-controls">
        <template v-if="!tenantStore.isConnected">
          <input
            v-model="keyInput"
            type="text"
            placeholder="Enter Tenant API Key"
            class="key-input"
            @keyup.enter="handleConnect"
          />
          <button @click="handleConnect" class="btn btn-primary">Connect</button>
        </template>
        <template v-else>
          <span class="connected-badge">Connected</span>
          <button @click="tenantStore.disconnect()" class="btn btn-secondary">Disconnect</button>
        </template>
      </div>
    </div>
  </header>
</template>

<style scoped>
.header {
  background: #1e293b;
  padding: 1rem 2rem;
  border-bottom: 1px solid #334155;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.title {
  color: #f1f5f9;
  font-size: 1.5rem;
  margin: 0;
}

.tenant-controls {
  display: flex;
  gap: 0.5rem;
  align-items: center;
}

.key-input {
  padding: 0.5rem 1rem;
  border: 1px solid #475569;
  border-radius: 4px;
  background: #0f172a;
  color: #f1f5f9;
  width: 240px;
}

.key-input::placeholder {
  color: #64748b;
}

.btn {
  padding: 0.5rem 1rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-primary {
  background: #3b82f6;
  color: white;
  border: none;
}

.btn-primary:hover {
  background: #2563eb;
}

.btn-secondary {
  background: transparent;
  color: #94a3b8;
  border: 1px solid #475569;
}

.btn-secondary:hover {
  background: #334155;
}

.connected-badge {
  background: #059669;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.875rem;
}
</style>
