import apiClient from './client';
import type { Call, CallDetail, CallListResponse, CallFilters } from '../types';

export async function fetchCalls(
  filters: CallFilters = {},
  limit = 20,
  offset = 0
): Promise<CallListResponse> {
  const params: Record<string, string | number> = { limit, offset };

  if (filters.status) params.status = filters.status;
  if (filters.start_date) params.start_date = filters.start_date;
  if (filters.end_date) params.end_date = filters.end_date;

  const response = await apiClient.get<CallListResponse>('/calls', { params });
  return response.data;
}

export async function fetchCallById(callId: string): Promise<CallDetail> {
  const response = await apiClient.get<CallDetail>(`/calls/${callId}`);
  return response.data;
}

export async function createCall(data: {
  from_number: string;
  to_number: string;
  direction: 'inbound' | 'outbound';
}): Promise<Call> {
  const response = await apiClient.post<Call>('/calls', data);
  return response.data;
}

export async function addCallEvent(
  callId: string,
  eventType: string,
  payload?: Record<string, unknown>
): Promise<void> {
  await apiClient.post(`/calls/${callId}/events`, {
    event_type: eventType,
    payload,
  });
}
