import axios from 'axios';

const apiClient = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

export function setTenantKey(key: string) {
  apiClient.defaults.headers.common['X-Tenant-Key'] = key;
}

export function clearTenantKey() {
  delete apiClient.defaults.headers.common['X-Tenant-Key'];
}

export default apiClient;
