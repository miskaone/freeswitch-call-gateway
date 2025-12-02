import { defineStore } from 'pinia';
import { ref, computed } from 'vue';
import type { Call, CallDetail, CallFilters, CallStatus } from '../types';
import { fetchCalls, fetchCallById } from '../api/calls';

export const useCallsStore = defineStore('calls', () => {
  const calls = ref<Call[]>([]);
  const currentCall = ref<CallDetail | null>(null);
  const total = ref(0);
  const loading = ref(false);
  const error = ref<string | null>(null);
  const filters = ref<CallFilters>({});
  const limit = ref(20);
  const offset = ref(0);

  const currentPage = computed(() => Math.floor(offset.value / limit.value) + 1);
  const totalPages = computed(() => Math.ceil(total.value / limit.value));

  async function loadCalls() {
    loading.value = true;
    error.value = null;
    try {
      const response = await fetchCalls(filters.value, limit.value, offset.value);
      calls.value = response.items;
      total.value = response.total;
    } catch (err: unknown) {
      const axiosErr = err as { response?: { data?: { detail?: string } } };
      error.value = axiosErr.response?.data?.detail || 'Failed to load calls';
      calls.value = [];
    } finally {
      loading.value = false;
    }
  }

  async function loadCallById(callId: string) {
    loading.value = true;
    error.value = null;
    try {
      currentCall.value = await fetchCallById(callId);
    } catch (err: unknown) {
      const axiosErr = err as { response?: { data?: { detail?: string } } };
      error.value = axiosErr.response?.data?.detail || 'Failed to load call';
      currentCall.value = null;
    } finally {
      loading.value = false;
    }
  }

  function setFilter(key: keyof CallFilters, value: CallStatus | string | undefined) {
    if (value) {
      filters.value[key] = value as CallStatus;
    } else {
      delete filters.value[key];
    }
    offset.value = 0;
  }

  function nextPage() {
    if (currentPage.value < totalPages.value) {
      offset.value += limit.value;
      loadCalls();
    }
  }

  function prevPage() {
    if (currentPage.value > 1) {
      offset.value -= limit.value;
      loadCalls();
    }
  }

  function goToPage(page: number) {
    offset.value = (page - 1) * limit.value;
    loadCalls();
  }

  return {
    calls,
    currentCall,
    total,
    loading,
    error,
    filters,
    limit,
    offset,
    currentPage,
    totalPages,
    loadCalls,
    loadCallById,
    setFilter,
    nextPage,
    prevPage,
    goToPage,
  };
});
