<script setup lang="ts">
import { useRouter } from 'vue-router';
import type { Call, CallStatus } from '../types';

defineProps<{
  calls: Call[];
}>();

const router = useRouter();

function getStatusClass(status: CallStatus): string {
  const classes: Record<CallStatus, string> = {
    pending: 'status-pending',
    initiating: 'status-initiating',
    ringing: 'status-ringing',
    active: 'status-active',
    completed: 'status-completed',
    failed: 'status-failed',
  };
  return classes[status] || '';
}

function getDirectionIcon(direction: string): string {
  return direction === 'inbound' ? '📥' : '📤';
}

function formatDate(dateStr: string): string {
  return new Date(dateStr).toLocaleString();
}

function viewCall(callId: string) {
  router.push(`/calls/${callId}`);
}
</script>

<template>
  <div class="table-container">
    <table class="calls-table">
      <thead>
        <tr>
          <th>Direction</th>
          <th>From</th>
          <th>To</th>
          <th>Status</th>
          <th>Started</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="call in calls" :key="call.id" @click="viewCall(call.id)" class="call-row">
          <td>
            <span class="direction">{{ getDirectionIcon(call.direction) }} {{ call.direction }}</span>
          </td>
          <td class="phone">{{ call.from_number }}</td>
          <td class="phone">{{ call.to_number }}</td>
          <td>
            <span class="status-badge" :class="getStatusClass(call.status)">
              {{ call.status }}
            </span>
          </td>
          <td class="date">{{ formatDate(call.started_at) }}</td>
          <td>
            <button class="view-btn" @click.stop="viewCall(call.id)">View</button>
          </td>
        </tr>
        <tr v-if="calls.length === 0">
          <td colspan="6" class="empty">No calls found</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.table-container {
  overflow-x: auto;
}

.calls-table {
  width: 100%;
  border-collapse: collapse;
  background: #1e293b;
  border-radius: 8px;
  overflow: hidden;
}

th, td {
  padding: 1rem;
  text-align: left;
  border-bottom: 1px solid #334155;
}

th {
  background: #0f172a;
  color: #94a3b8;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.75rem;
  letter-spacing: 0.05em;
}

.call-row {
  cursor: pointer;
  transition: background 0.2s;
}

.call-row:hover {
  background: #334155;
}

.direction {
  text-transform: capitalize;
}

.phone {
  font-family: monospace;
  color: #e2e8f0;
}

.date {
  color: #94a3b8;
  font-size: 0.875rem;
}

.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
}

.status-pending { background: #fbbf24; color: #1e293b; }
.status-initiating { background: #fb923c; color: #1e293b; }
.status-ringing { background: #a78bfa; color: white; }
.status-active { background: #22c55e; color: white; }
.status-completed { background: #3b82f6; color: white; }
.status-failed { background: #ef4444; color: white; }

.view-btn {
  padding: 0.375rem 0.75rem;
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.875rem;
}

.view-btn:hover {
  background: #2563eb;
}

.empty {
  text-align: center;
  color: #64748b;
  padding: 2rem;
}
</style>
