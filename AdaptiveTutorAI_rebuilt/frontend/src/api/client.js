const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  })
  const text = await response.text()
  const data = text ? JSON.parse(text) : null
  if (!response.ok) {
    const message = data?.detail || data?.message || 'Request failed'
    throw new Error(message)
  }
  return data
}

export const api = {
  health: () => request('/health'),
  register: (payload) => request('/auth/register', { method: 'POST', body: JSON.stringify(payload) }),
  login: (payload) => request('/auth/login', { method: 'POST', body: JSON.stringify(payload) }),
  curriculum: () => request('/curriculum'),
  topics: () => request('/topics'),
  topic: (id) => request(`/topics/${id}`),
  startSession: (payload) => request('/sessions/start', { method: 'POST', body: JSON.stringify(payload) }),
  hint: (sessionId, payload) => request(`/sessions/${sessionId}/hint`, { method: 'POST', body: JSON.stringify(payload) }),
  submit: (sessionId, payload) => request(`/sessions/${sessionId}/submit`, { method: 'POST', body: JSON.stringify(payload) }),
  dashboard: (studentId) => request(`/dashboard/${studentId}`),
  analytics: (studentId) => request(`/analytics/${studentId}`),
}
