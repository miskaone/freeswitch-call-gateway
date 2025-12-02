<script setup lang="ts">
import type { CallEvent } from '../types';

defineProps<{
  events: CallEvent[];
}>();

function formatTime(dateStr: string): string {
  return new Date(dateStr).toLocaleString();
}

function getEventIcon(eventType: string): string {
  const icons: Record<string, string> = {
    created: '🆕',
    initiating: '📞',
    ringing: '🔔',
    answered: '✅',
    bridged: '🔗',
    held: '⏸️',
    unheld: '▶️',
    transferred: '↔️',
    hung_up: '📴',
    failed: '❌',
  };
  return icons[eventType] || '📌';
}

function parsePayload(payload: string | null): Record<string, unknown> | null {
  if (!payload) return null;
  try {
    return JSON.parse(payload);
  } catch {
    return null;
  }
}
</script>

<template>
  <div class="events-timeline">
    <h3 class="events-title">Call Events</h3>
    <div class="timeline">
      <div v-for="event in events" :key="event.id" class="event-item">
        <div class="event-icon">{{ getEventIcon(event.event_type) }}</div>
        <div class="event-content">
          <div class="event-header">
            <span class="event-type">{{ event.event_type }}</span>
            <span class="event-time">{{ formatTime(event.created_at) }}</span>
          </div>
          <div v-if="parsePayload(event.payload)" class="event-payload">
            <pre>{{ JSON.stringify(parsePayload(event.payload), null, 2) }}</pre>
          </div>
        </div>
      </div>
      <div v-if="events.length === 0" class="no-events">
        No events recorded
      </div>
    </div>
  </div>
</template>

<style scoped>
.events-timeline {
  background: #1e293b;
  border-radius: 8px;
  padding: 1.5rem;
}

.events-title {
  color: #f1f5f9;
  margin: 0 0 1.5rem 0;
  font-size: 1.125rem;
}

.timeline {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.event-item {
  display: flex;
  gap: 1rem;
  padding: 1rem;
  background: #0f172a;
  border-radius: 8px;
  border-left: 3px solid #3b82f6;
}

.event-icon {
  font-size: 1.5rem;
  flex-shrink: 0;
}

.event-content {
  flex: 1;
  min-width: 0;
}

.event-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}

.event-type {
  color: #e2e8f0;
  font-weight: 600;
  text-transform: capitalize;
}

.event-time {
  color: #64748b;
  font-size: 0.875rem;
}

.event-payload {
  background: #1e293b;
  padding: 0.75rem;
  border-radius: 4px;
  overflow-x: auto;
}

.event-payload pre {
  margin: 0;
  color: #94a3b8;
  font-size: 0.75rem;
  font-family: monospace;
}

.no-events {
  color: #64748b;
  text-align: center;
  padding: 2rem;
}
</style>
