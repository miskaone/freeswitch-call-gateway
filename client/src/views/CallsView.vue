<script setup lang="ts">
import { onMounted, watch } from 'vue';
import { useCallsStore } from '../stores/calls';
import { useTenantStore } from '../stores/tenant';
import CallTable from '../components/CallTable.vue';
import type { CallStatus } from '../types';

const callsStore = useCallsStore();
const tenantStore = useTenantStore();

const statusOptions: { value: CallStatus | ''; label: string }[] = [
  { value: '', label: 'All Status' },
  { value: 'pending', label: 'Pending' },
  { value: 'initiating', label: 'Initiating' },
  { value: 'ringing', label: 'Ringing' },
  { value: 'active', label: 'Active' },
  { value: 'completed', label: 'Completed' },
  { value: 'failed', label: 'Failed' },
];

function handleStatusChange(event: Event) {
  const target = event.target as HTMLSelectElement;
  callsStore.setFilter('status', target.value as CallStatus || undefined);
  callsStore.loadCalls();
}

watch(
  () => tenantStore.isConnected,
  (connected) => {
    if (connected) {
      callsStore.loadCalls();
    }
  }
);

onMounted(() => {
  if (tenantStore.isConnected) {
    callsStore.loadCalls();
  }
});
</script>

<template>
  <div class="calls-view">
    <template v-if="!tenantStore.isConnected">
      <div class="connect-prompt">
        <h2>Welcome to FreeSWITCH Call Gateway</h2>
        <p>Enter your Tenant API Key above to view your calls.</p>
        <p class="hint">Demo key: <code>demo-tenant-key-123</code></p>
      </div>
    </template>

    <template v-else>
      <div class="controls">
        <div class="filters">
          <select
            class="filter-select"
            :value="callsStore.filters.status || ''"
            @change="handleStatusChange"
          >
            <option v-for="opt in statusOptions" :key="opt.value" :value="opt.value">
              {{ opt.label }}
            </option>
          </select>
        </div>

        <div class="summary">
          Showing {{ callsStore.calls.length }} of {{ callsStore.total }} calls
        </div>
      </div>

      <div v-if="callsStore.loading" class="loading">Loading calls...</div>
      <div v-else-if="callsStore.error" class="error">{{ callsStore.error }}</div>
      <template v-else>
        <CallTable :calls="callsStore.calls" />

        <div v-if="callsStore.totalPages > 1" class="pagination">
          <button
            @click="callsStore.prevPage()"
            :disabled="callsStore.currentPage === 1"
            class="page-btn"
          >
            Previous
          </button>
          <span class="page-info">
            Page {{ callsStore.currentPage }} of {{ callsStore.totalPages }}
          </span>
          <button
            @click="callsStore.nextPage()"
            :disabled="callsStore.currentPage === callsStore.totalPages"
            class="page-btn"
          >
            Next
          </button>
        </div>
      </template>
    </template>
  </div>
</template>

<style scoped>
.calls-view {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.connect-prompt {
  text-align: center;
  padding: 4rem 2rem;
  background: #1e293b;
  border-radius: 8px;
}

.connect-prompt h2 {
  color: #f1f5f9;
  margin: 0 0 1rem 0;
}

.connect-prompt p {
  color: #94a3b8;
  margin: 0.5rem 0;
}

.hint code {
  background: #0f172a;
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  color: #3b82f6;
}

.controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.filter-select {
  padding: 0.5rem 1rem;
  border: 1px solid #475569;
  border-radius: 4px;
  background: #1e293b;
  color: #f1f5f9;
  cursor: pointer;
}

.summary {
  color: #94a3b8;
  font-size: 0.875rem;
}

.loading, .error {
  text-align: center;
  padding: 2rem;
  color: #94a3b8;
}

.error {
  color: #ef4444;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  margin-top: 1.5rem;
}

.page-btn {
  padding: 0.5rem 1rem;
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.page-btn:disabled {
  background: #475569;
  cursor: not-allowed;
}

.page-info {
  color: #94a3b8;
}
</style>
