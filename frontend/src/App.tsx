import { useEffect, useState } from 'react'
import {
  Activity,
  CloudFog,
  Cpu,
  Database,
  Layers,
  Navigation,
  PlusCircle,
  Radio,
  ShieldCheck,
} from 'lucide-react'
import { CityDigitalTwin3D } from './components/CityDigitalTwin3D'
import { fetchHealth, fetchObservations, ingestSampleObservation } from './services/api'

export function App() {
  const [backendOnline, setBackendOnline] = useState<boolean>(false)
  const [obsCount, setObsCount] = useState<number>(0)
  const [showCongestion, setShowCongestion] = useState(true)
  const [showRoutes, setShowRoutes] = useState(true)
  const [showEmissions, setShowEmissions] = useState(true)
  const [showHotspots, setShowHotspots] = useState(true)
  const [activeIntersection, setActiveIntersection] = useState('INT-01')
  const [ingestStatus, setIngestStatus] = useState<string | null>(null)

  useEffect(() => {
    fetchHealth()
      .then(() => setBackendOnline(true))
      .catch(() => setBackendOnline(false))

    fetchObservations()
      .then((res) => setObsCount(res.total))
      .catch(() => {})
  }, [])

  const handleIngest = async () => {
    try {
      setIngestStatus('Ingesting...')
      const res = await ingestSampleObservation()
      setIngestStatus(`Accepted ${res.accepted} (Quality: ${res.quality_scores[0]})`)
      setObsCount((c) => c + res.accepted)
    } catch {
      setIngestStatus('Backend offline — start uvicorn on :8000')
    }
  }

  return (
    <div className="flex min-h-screen flex-col bg-slate-950 text-slate-100">
      {/* Top Navigation */}
      <header className="flex items-center justify-between border-b border-slate-800/80 bg-slate-900/60 px-6 py-3 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-500/15 text-emerald-400 ring-1 ring-emerald-500/30">
            <Activity className="h-5 w-5" />
          </div>
          <div>
            <h1 className="text-base font-bold tracking-tight text-white">EcoTwin</h1>
            <p className="text-xs text-slate-400">AI Traffic & Environmental Digital Twin</p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 rounded-full border border-slate-700/80 bg-slate-900 px-3 py-1 text-xs">
            <Radio className={`h-3.5 w-3.5 ${backendOnline ? 'text-emerald-400' : 'text-amber-400'}`} />
            <span>{backendOnline ? 'FastAPI Connected' : 'API Standby'}</span>
          </div>
          <button
            onClick={handleIngest}
            className="flex items-center gap-1.5 rounded-xl bg-emerald-500 px-3.5 py-1.5 text-xs font-semibold text-slate-950 transition hover:bg-emerald-400"
          >
            <PlusCircle className="h-3.5 w-3.5" />
            Ingest Sample Observation
          </button>
        </div>
      </header>

      {/* Main Workspace */}
      <main className="grid flex-1 grid-cols-1 gap-4 p-4 lg:grid-cols-12">
        {/* Left Sidebar: Layers & Provenance */}
        <aside className="flex flex-col gap-4 lg:col-span-3">
          <section className="rounded-2xl border border-slate-800/80 bg-slate-900/50 p-4">
            <div className="mb-3 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
              <Layers className="h-4 w-4 text-emerald-400" />
              3D Map Layers
            </div>
            <div className="space-y-2 text-sm">
              {[
                { label: 'Road Congestion', state: showCongestion, set: setShowCongestion },
                { label: 'PPO Optimized Routes', state: showRoutes, set: setShowRoutes },
                { label: 'CO2 / NOx Heatmap', state: showEmissions, set: setShowEmissions },
                { label: 'Pollution Hotspots', state: showHotspots, set: setShowHotspots },
              ].map((layer) => (
                <label
                  key={layer.label}
                  className="flex cursor-pointer items-center justify-between rounded-xl border border-slate-800/80 bg-slate-950/60 px-3 py-2 hover:border-slate-700"
                >
                  <span className="text-slate-200">{layer.label}</span>
                  <input
                    type="checkbox"
                    checked={layer.state}
                    onChange={(e) => layer.set(e.target.checked)}
                    className="h-4 w-4 accent-emerald-500"
                  />
                </label>
              ))}
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800/80 bg-slate-900/50 p-4">
            <div className="mb-3 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
              <Database className="h-4 w-4 text-sky-400" />
              Data Provenance
            </div>
            <div className="space-y-2 text-xs text-slate-300">
              <div className="flex justify-between rounded-lg bg-slate-950/60 px-3 py-2">
                <span>Stored Observations</span>
                <span className="font-semibold text-white">{obsCount}</span>
              </div>
              <div className="flex justify-between rounded-lg bg-slate-950/60 px-3 py-2">
                <span>Data Isolation</span>
                <span className="font-semibold text-emerald-400">ORG-001</span>
              </div>
              {ingestStatus && (
                <div className="rounded-lg border border-emerald-500/30 bg-emerald-500/10 px-3 py-2 text-emerald-300">
                  {ingestStatus}
                </div>
              )}
            </div>
          </section>
        </aside>

        {/* Center 3D Digital Twin */}
        <section className="min-h-[420px] lg:col-span-6">
          <CityDigitalTwin3D
            showCongestion={showCongestion}
            showRoutes={showRoutes}
            showEmissions={showEmissions}
            showHotspots={showHotspots}
            activeIntersection={activeIntersection}
            onSelectIntersection={setActiveIntersection}
          />
        </section>

        {/* Right Panel: Model 1 & Model 2 */}
        <aside className="flex flex-col gap-4 lg:col-span-3">
          <section className="rounded-2xl border border-slate-800/80 bg-slate-900/50 p-4">
            <div className="mb-3 flex items-center justify-between">
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                <Cpu className="h-4 w-4 text-sky-400" />
                Model 1: Traffic AI
              </div>
              <span className="rounded-full bg-sky-500/15 px-2 py-0.5 text-[10px] font-medium text-sky-300">
                PPO RL
              </span>
            </div>
            <div className="grid grid-cols-2 gap-2 text-xs">
              <div className="rounded-xl bg-slate-950/70 p-3">
                <div className="text-slate-400">Selected Node</div>
                <div className="mt-1 font-semibold text-white">{activeIntersection}</div>
              </div>
              <div className="rounded-xl bg-slate-950/70 p-3">
                <div className="text-slate-400">Avg Speed</div>
                <div className="mt-1 font-semibold text-emerald-400">34.8 km/h</div>
              </div>
              <div className="col-span-2 flex items-center justify-between rounded-xl bg-slate-950/70 p-3">
                <span className="flex items-center gap-1.5 text-slate-300">
                  <Navigation className="h-3.5 w-3.5 text-sky-400" />
                  Dynamic Rerouting
                </span>
                <span className="font-semibold text-sky-300">Active</span>
              </div>
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800/80 bg-slate-900/50 p-4">
            <div className="mb-3 flex items-center justify-between">
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                <CloudFog className="h-4 w-4 text-amber-400" />
                Model 2: Emissions
              </div>
              <span className="rounded-full bg-amber-500/15 px-2 py-0.5 text-[10px] font-medium text-amber-300">
                COPERT-v5
              </span>
            </div>
            <div className="grid grid-cols-2 gap-2 text-xs">
              <div className="rounded-xl bg-slate-950/70 p-3">
                <div className="text-slate-400">CO2 Est.</div>
                <div className="mt-1 font-semibold text-amber-300">185 g/km</div>
              </div>
              <div className="rounded-xl bg-slate-950/70 p-3">
                <div className="text-slate-400">NOx / PM2.5</div>
                <div className="mt-1 font-semibold text-rose-400">42 / 3.1</div>
              </div>
              <div className="col-span-2 flex items-center justify-between rounded-xl bg-slate-950/70 p-3">
                <span className="flex items-center gap-1.5 text-slate-300">
                  <ShieldCheck className="h-3.5 w-3.5 text-emerald-400" />
                  Measured vs Estimated
                </span>
                <span className="font-semibold text-slate-200">Separated</span>
              </div>
            </div>
          </section>
        </aside>
      </main>
    </div>
  )
}

export default App
