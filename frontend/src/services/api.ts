export interface HealthStatus {
  status: string
  service: string
  version: string
}

export interface TrafficObservationItem {
  id: string
  source_id: string
  vehicle_count: number | null
  average_speed: number | null
  observation_status: 'observed' | 'estimated' | 'simulated'
  observed_at: string
}

export async function fetchHealth(): Promise<HealthStatus> {
  const res = await fetch('/health')
  if (!res.ok) throw new Error('Backend unreachable')
  return res.json()
}

export async function fetchObservations(): Promise<{ items: TrafficObservationItem[]; total: number }> {
  const res = await fetch('/api/v1/traffic/observations?limit=20')
  if (!res.ok) throw new Error('Failed to fetch observations')
  return res.json()
}

export async function ingestSampleObservation(): Promise<{ accepted: number; quality_scores: number[] }> {
  const res = await fetch('/api/v1/ingestion/json', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      source_id: `SRC-UI-${Date.now()}`,
      organization_id: 'ORG-001',
      location: { latitude: 17.385, longitude: 78.486 },
      traffic: {
        vehicle_count: Math.floor(60 + Math.random() * 80),
        average_speed: Number((25 + Math.random() * 25).toFixed(1)),
        queue_length: 14.5,
        waiting_time: 32.0,
      },
      environment: { co2: null, nox: null, pm25: null, pm10: null },
      metadata: {
        source_type: 'external_sensor',
        data_status: 'observed',
        confidence: 0.94,
        timestamp: new Date().toISOString(),
        unit_system: 'metric',
      },
    }),
  })
  if (!res.ok) throw new Error('Ingestion failed')
  return res.json()
}
