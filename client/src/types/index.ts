export type CallDirection = 'inbound' | 'outbound';
export type CallStatus = 'pending' | 'initiating' | 'ringing' | 'active' | 'completed' | 'failed';

export interface CallEvent {
  id: string;
  call_id: string;
  event_type: string;
  payload: string | null;
  created_at: string;
}

export interface Call {
  id: string;
  tenant_id: string;
  direction: CallDirection;
  from_number: string;
  to_number: string;
  status: CallStatus;
  started_at: string;
  ended_at: string | null;
}

export interface CallDetail extends Call {
  events: CallEvent[];
}

export interface CallListResponse {
  items: Call[];
  total: number;
  limit: number;
  offset: number;
}

export interface CallFilters {
  status?: CallStatus;
  start_date?: string;
  end_date?: string;
}
