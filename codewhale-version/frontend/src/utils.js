import api from '@/api'

export function getTodayTimestamp() {
  const d = new Date()
  d.setHours(0, 0, 0, 0)
  return d.getTime()
}

export function formatDate(ts) {
  if (!ts) return new Date().toISOString().split('T')[0]
  const d = new Date(ts)
  return d.toISOString().split('T')[0]
}

export async function stationsOptions() {
  try {
    const res = await api.get('/stations')
    return res.data.map((s) => ({ label: s.name, value: s.id }))
  } catch {
    return []
  }
}
