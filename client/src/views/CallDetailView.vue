<script setup lang="ts">
import { onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useCallsStore } from '../stores/calls';
import { useTenantStore } from '../stores/tenant';
import CallEventList from '../components/CallEventList.vue';

const props = defineProps<{
  id: string;
}>();

const router = useRouter();
const callsStore = useCallsStore();
const tenantStore = useTenantStore();

function formatDate(dateStr: string | null): string {
  if (!dateStr) return 'N/A';
  return new Date(dateStr).toLocaleString();
}

function goBack() {
  router.push('/');
}

onMounted(() => {
  if (tenantStore.isConnected) {
    callsStore.loadCallById(props.id);
  }
});
</script>

<template>
  <div class="call-detail">
    <button @click="goBack" class="back-btn">← Back to Calls</button>

    <div v-if="callsStore.loading" class="loading">Loading call details...</div>
    <div v-else-if="callsStore.error" class="error">{{ callsStore.error }}</div>
    <template v-else-if="callsStore.currentCall">
      <div class="call-info">
        <h2 class="call-title">Call Details</h2>

        <div class="info-grid">
          <div class="info-item">
            <span class="label">Call ID</span>
            <span class="value mono">{{ callsStore.currentCall.id }}</span>
          </div>
          <div class="info-item">
            <span class="label">Direction</span>
            <span class="value">
              {{ callsStore.currentCall.direction === 'inbound' ? '📥' : '📤' }}
              {{ callsStore.currentCall.direction }}
            </span>
          </div>
          <div class="info-item">
            <span class="label">From</span>
            <span class="value mono">{{ callsStore.currentCall.from_number }}</span>
          </div>
          <div class="info-item">
            <span class="label">To</span>
            <span class="value mono">{{ callsStore.currentCall.to_number }}</span>
          </div>
          <div class="info-item">
            <span class="label">Status</span>
            <span class="value status" :class="'status-' + callsStore.currentCall.status">
              {{ callsStore.currentCall.status }}
            </span>
          </div>
          <div class="info-item">
            <span class="label">Started At</span>
            <span class="value">{{ formatDate(callsStore.currentCall.started_at) }}</span>
          </div>
          <div class="info-item">
            <span class="label">Ended At</span>
            <span class="value">{{ formatDate(callsStore.currentCall.ended_at) }}</span>
          </div>
        </div>
      </div>

      <CallEventList :events="callsStore.currentCall.events" />
    </template>
  </div>
</template>

<style scoped>
.call-detail {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.back-btn {
  padding: 0.5rem 1rem;
  background: transparent;
  color: #94a3b8;
  border: 1px solid #475569;
  border-radius: 4px;
  cursor: pointer;
  margin-bottom: 1.5rem;
}

.back-btn:hover {
  background: #334155;
}

.loading, .error {
  text-align: center;
  padding: 2rem;
  color: #94a3b8;
}

.error {
  color: #ef4444;
}

.call-info {
  background: #1e293b;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 1.5rem;
}

.call-title {
  color: #f1f5f9;
  margin: 0 0 1.5rem 0;
  font-size: 1.25rem;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.label {
  color: #64748b;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.value {
  color: #e2e8f0;
  font-size: 1rem;
}

.value.mono {
  font-family: monospace;
}

.status {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  width: fit-content;
}

.status-pending { background: #fbbf24; color: #1e293b; }
.status-initiating { background: #fb923c; color: #1e293b; }
.status-ringing { background: #a78bfa; color: white; }
.status-active { background: #22c55e; color: white; }
.status-completed { background: #3b82f6; color: white; }
.status-failed { background: #ef4444; color: white; }
</style>
