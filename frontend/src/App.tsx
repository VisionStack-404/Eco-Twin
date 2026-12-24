import { useEffect, useState } from 'react'
import {
  Activity,
  BarChart3,
  Building2,
  CheckCircle2,
  CloudFog,
  Compass,
  Cpu,
  Database,
  Download,
  GitBranch,
  Globe,
  LayoutDashboard,
  LogOut,
  MapPin,
  Navigation,
  Radio,
  ShieldCheck,
  Sliders,
  UserCheck,
  Users,
} from 'lucide-react'
import { CityDigitalTwin3D } from './components/CityDigitalTwin3D'
import { fetchHealth, ingestSampleObservation } from './services/api'

type AuthStep = 'auth' | 'role' | 'workspace'
type AuthMode = 'login' | 'register' | 'recover'
type UserRole = 'Employee' | 'Data Provider' | 'Client / Stakeholder'
type ScreenId =
  | 'dashboard'
  | 'sources'
  | 'study_area'
  | 'pipeline'
  | 'model1'
  | 'model2'
  | 'city3d'
  | 'analytics'
  | 'client_portal'

const ROLE_TABS: Record<UserRole, { id: ScreenId; label: string; icon: typeof LayoutDashboard }[]> = {
  Employee: [
    { id: 'dashboard', label: 'Employee Dashboard', icon: LayoutDashboard },
    { id: 'sources', label: 'Data Sources', icon: Database },
    { id: 'study_area', label: 'Study Area', icon: Compass },
    { id: 'pipeline', label: 'Data Pipeline', icon: GitBranch },
    { id: 'model1', label: 'Model 1: Traffic AI', icon: Cpu },
    { id: 'model2', label: 'Model 2: Emissions', icon: CloudFog },
    { id: 'city3d', label: 'Live 3D City', icon: MapPin },
    { id: 'analytics', label: 'Analytics & Reports', icon: BarChart3 },
    { id: 'client_portal', label: 'Client Access', icon: Users },
  ],
  'Data Provider': [
    { id: 'sources', label: 'Data Sources', icon: Database },
    { id: 'pipeline', label: 'Data Pipeline', icon: GitBranch },
  ],
  'Client / Stakeholder': [
    { id: 'client_portal', label: 'Client Portal', icon: Globe },
    { id: 'city3d', label: 'Live 3D City', icon: MapPin },
    { id: 'analytics', label: 'Analytics & Reports', icon: BarChart3 },
  ],
}

export function App() {
  const [step, setStep] = useState<AuthStep>('auth')
  const [authMode, setAuthMode] = useState<AuthMode>('login')
  const [role, setRole] = useState<UserRole>('Employee')
  const [screen, setScreen] = useState<ScreenId>('dashboard')
  const [backendOnline, setBackendOnline] = useState(false)
  const [activeIntersection, setActiveIntersection] = useState('INT-01')
  const [directions, setDirections] = useState<Record<string, boolean>>({
    North: true,
    South: true,
    East: true,
    West: true,
  })
  const [routeAlgo, setRouteAlgo] = useState<'Dijkstra' | 'A*'>('Dijkstra')
  const [ingestMsg, setIngestMsg] = useState<string | null>(null)
  const [authNotice, setAuthNotice] = useState<string | null>(null)

  useEffect(() => {
    fetchHealth()
      .then(() => setBackendOnline(true))
      .catch(() => setBackendOnline(false))
  }, [])

  const selectRoleAndEnter = (chosen: UserRole) => {
    setRole(chosen)
    setScreen(ROLE_TABS[chosen][0].id)
    setStep('workspace')
  }

  const handleIngest = async () => {
    try {
      const res = await ingestSampleObservation()
      setIngestMsg(`Ingested ${res.accepted} observation (Quality Score: ${res.quality_scores[0]})`)
    } catch {
      setIngestMsg('Backend offline — run: python -m uvicorn app.main:app --app-dir backend --reload --port 8000')
    }
  }

  // SCREEN 1 — LOGIN / SIGN UP / PASSWORD RECOVERY
  if (step === 'auth') {
    return (
      <div className="flex min-h-screen items-center justify-center bg-[#F8F2E8] p-4">
        <div className="w-full max-w-md rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-8 shadow-sm">
          <div className="mb-6 flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-[#477A35]/15 text-[#477A35]">
              <Activity className="h-6 w-6" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-[#292820]">EcoTwin</h1>
              <p className="text-xs font-medium text-[#477A35]">Smart Traffic. Greener Tomorrow.</p>
            </div>
          </div>

          <div className="mb-5 flex rounded-xl bg-[#F8F2E8] p-1 text-xs font-semibold">
            {(['login', 'register', 'recover'] as const).map((m) => (
              <button
                key={m}
                onClick={() => {
                  setAuthMode(m)
                  setAuthNotice(null)
                }}
                className={`flex-1 rounded-lg py-2 capitalize transition ${
                  authMode === m ? 'bg-[#512A0C] text-white' : 'text-[#292820] hover:bg-[#E9DCC9]/60'
                }`}
              >
                {m === 'recover' ? 'Reset' : m}
              </button>
            ))}
          </div>

          <div className="space-y-4">
            {authMode === 'register' && (
              <div>
                <label className="mb-1 block text-xs font-medium text-[#292820]">Full Name</label>
                <input
                  type="text"
                  defaultValue="Varun"
                  className="w-full rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/40 px-3.5 py-2.5 text-sm outline-none focus:border-[#477A35]"
                />
              </div>
            )}
            <div>
              <label className="mb-1 block text-xs font-medium text-[#292820]">Email Address</label>
              <input
                type="email"
                defaultValue="varun@ecotwin.ai"
                className="w-full rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/40 px-3.5 py-2.5 text-sm outline-none focus:border-[#477A35]"
              />
            </div>
            {authMode !== 'recover' && (
              <div>
                <label className="mb-1 block text-xs font-medium text-[#292820]">Password</label>
                <input
                  type="password"
                  defaultValue="••••••••••"
                  className="w-full rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/40 px-3.5 py-2.5 text-sm outline-none focus:border-[#477A35]"
                />
              </div>
            )}

            {authNotice && (
              <div className="rounded-xl border border-[#477A35]/30 bg-[#477A35]/10 px-3 py-2 text-xs text-[#34451B]">
                {authNotice}
              </div>
            )}

            <button
              onClick={() => {
                if (authMode === 'recover') {
                  setAuthNotice('Password recovery link sent to your email.')
                } else {
                  setStep('role')
                }
              }}
              className="w-full rounded-xl bg-[#512A0C] py-2.5 text-sm font-semibold text-white transition hover:bg-[#34451B]"
            >
              {authMode === 'login' ? 'Login' : authMode === 'register' ? 'Create Account' : 'Send Recovery Link'}
            </button>
          </div>
        </div>
      </div>
    )
  }

  // SCREEN 2 — ROLE SELECTION
  if (step === 'role') {
    const roles: { id: UserRole; sub: string; icon: typeof Building2 }[] = [
      { id: 'Employee', sub: 'Operations Dashboard & AI Analysis', icon: Building2 },
      { id: 'Data Provider', sub: 'Data Management & Sensor Feeds', icon: UserCheck },
      { id: 'Client / Stakeholder', sub: 'Authorized Study Areas & Reports', icon: Globe },
    ]
    return (
      <div className="flex min-h-screen items-center justify-center bg-[#F8F2E8] p-4">
        <div className="w-full max-w-3xl rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-8 shadow-sm">
          <h2 className="text-center text-2xl font-bold text-[#292820]">Choose Your Role</h2>
          <p className="mt-1 text-center text-sm text-[#512A0C]/80">
            Role-based access control tailors your EcoTwin workspace
          </p>
          <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
            {roles.map((r) => {
              const Icon = r.icon
              return (
                <button
                  key={r.id}
                  onClick={() => selectRoleAndEnter(r.id)}
                  className="flex flex-col items-center rounded-2xl border border-[#E9DCC9] bg-[#F8F2E8]/60 p-6 text-center transition hover:border-[#477A35] hover:bg-[#477A35]/5"
                >
                  <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-[#477A35]/15 text-[#477A35]">
                    <Icon className="h-6 w-6" />
                  </div>
                  <div className="mt-3 font-bold text-[#292820]">{r.id}</div>
                  <div className="mt-1 text-xs text-[#512A0C]/75">{r.sub}</div>
                </button>
              )
            })}
          </div>
        </div>
      </div>
    )
  }

  // SCREENS 3–11 — ROLE-BASED WORKSPACE
  const tabs = ROLE_TABS[role]

  return (
    <div className="flex min-h-screen bg-[#F8F2E8] text-[#292820]">
      {/* Sidebar */}
      <aside className="flex w-64 flex-col border-r border-[#E9DCC9] bg-[#512A0C] p-4 text-white">
        <div className="mb-6 flex items-center gap-2.5 px-2">
          <Activity className="h-6 w-6 text-[#E9DCC9]" />
          <div>
            <div className="font-bold">EcoTwin</div>
            <div className="text-[11px] text-[#E9DCC9]">{role}</div>
          </div>
        </div>
        <nav className="flex-1 space-y-1">
          {tabs.map((t) => {
            const Icon = t.icon
            const active = screen === t.id
            return (
              <button
                key={t.id}
                onClick={() => setScreen(t.id)}
                className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-sm transition ${
                  active ? 'bg-[#477A35] font-semibold text-white' : 'text-[#F8F2E8]/85 hover:bg-white/10'
                }`}
              >
                <Icon className="h-4 w-4 shrink-0" />
                <span>{t.label}</span>
              </button>
            )
          })}
        </nav>
        <div className="space-y-1 border-t border-white/15 pt-3">
          <button
            onClick={() => setStep('role')}
            className="flex w-full items-center gap-2 rounded-xl px-3 py-2 text-xs text-[#E9DCC9] hover:bg-white/10"
          >
            <Sliders className="h-4 w-4" /> Switch Role
          </button>
          <button
            onClick={() => setStep('auth')}
            className="flex w-full items-center gap-2 rounded-xl px-3 py-2 text-xs text-[#E9DCC9] hover:bg-white/10"
          >
            <LogOut className="h-4 w-4" /> Logout
          </button>
        </div>
      </aside>

      {/* Main Area */}
      <div className="flex flex-1 flex-col">
        <header className="flex flex-wrap items-center justify-between gap-3 border-b border-[#E9DCC9] bg-[#FFFFFF] px-6 py-3.5">
          <div>
            <h1 className="text-base font-bold text-[#292820]">
              {tabs.find((t) => t.id === screen)?.label}
            </h1>
            <p className="text-xs text-[#512A0C]/75">Smart Traffic. Greener Tomorrow.</p>
          </div>
          <div className="flex items-center gap-3">
            <span className="flex items-center gap-1.5 rounded-full border border-[#E9DCC9] bg-[#F8F2E8] px-3 py-1 text-xs font-medium">
              <Radio className={`h-3.5 w-3.5 ${backendOnline ? 'text-[#477A35]' : 'text-amber-600'}`} />
              {backendOnline ? 'FastAPI Connected' : 'Simulation / Standby'}
            </span>
            <button
              onClick={handleIngest}
              className="rounded-xl bg-[#477A35] px-4 py-1.5 text-xs font-semibold text-white transition hover:bg-[#34451B]"
            >
              Ingest Sample Observation
            </button>
          </div>
        </header>

        <main className="flex-1 space-y-5 p-6">
          {ingestMsg && (
            <div className="rounded-xl border border-[#477A35]/40 bg-[#477A35]/10 px-4 py-2.5 text-xs font-medium text-[#34451B]">
              {ingestMsg}
            </div>
          )}

          {/* SCREEN 3 — EMPLOYEE DASHBOARD */}
          {screen === 'dashboard' && (
            <div className="space-y-5">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-4">
                {[
                  { label: 'Active Study Areas', value: '4 Zones', tone: 'text-[#477A35]' },
                  { label: 'Data Sources', value: '6 Connected', tone: 'text-[#512A0C]' },
                  { label: 'Model 1 (Traffic)', value: 'Ready (v1.0)', tone: 'text-[#34451B]' },
                  { label: 'Model 2 (CO2 Est.)', value: '-28% vs Baseline', tone: 'text-[#477A35]' },
                ].map((kpi) => (
                  <div key={kpi.label} className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-4 shadow-sm">
                    <div className="text-xs text-[#512A0C]/75">{kpi.label}</div>
                    <div className={`mt-1 text-xl font-bold ${kpi.tone}`}>{kpi.value}</div>
                  </div>
                ))}
              </div>
              <div className="h-[420px]">
                <CityDigitalTwin3D
                  showCongestion
                  showRoutes
                  showEmissions
                  showHotspots
                  activeIntersection={activeIntersection}
                  onSelectIntersection={setActiveIntersection}
                />
              </div>
            </div>
          )}

          {/* SCREEN 4 — DATA SOURCE CONFIGURATION */}
          {screen === 'sources' && (
            <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-6 shadow-sm">
              <h2 className="text-lg font-bold text-[#292820]">Data Source Configuration</h2>
              <p className="mt-1 text-xs text-[#512A0C]/75">
                Configure Traffic APIs, Government Feeds, IoT Sensors, Camera Streams, and Dataset Uploads.
              </p>
              <div className="mt-4 overflow-x-auto">
                <table className="w-full text-left text-sm">
                  <thead>
                    <tr className="border-b border-[#E9DCC9] text-xs text-[#512A0C]">
                      <th className="py-2">Source Name</th>
                      <th className="py-2">Type</th>
                      <th className="py-2">Format</th>
                      <th className="py-2">Status</th>
                      <th className="py-2">Quality</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-[#E9DCC9]/60">
                    {[
                      { name: 'City Traffic API', type: 'government_api', fmt: 'JSON', status: 'Active', q: '0.96' },
                      { name: 'Junction IoT Loop #12', type: 'external_sensor', fmt: 'JSON', status: 'Active', q: '0.94' },
                      { name: 'SUMO / TraCI Sim', type: 'sumo_traci', fmt: 'TraCI', status: 'Simulated', q: '1.00' },
                      { name: 'CSV Historical Upload', type: 'dataset_upload', fmt: 'CSV', status: 'Validated', q: '0.89' },
                    ].map((s) => (
                      <tr key={s.name}>
                        <td className="py-3 font-medium">{s.name}</td>
                        <td className="py-3 text-xs">{s.type}</td>
                        <td className="py-3 text-xs">{s.fmt}</td>
                        <td className="py-3">
                          <span className="rounded-full bg-[#477A35]/15 px-2.5 py-0.5 text-xs font-semibold text-[#477A35]">
                            {s.status}
                          </span>
                        </td>
                        <td className="py-3 font-semibold">{s.q}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {/* SCREEN 5 — STUDY AREA CONFIGURATION */}
          {screen === 'study_area' && (
            <div className="grid grid-cols-1 gap-5 lg:grid-cols-3">
              <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-5 shadow-sm">
                <h2 className="text-base font-bold text-[#292820]">Directional Scope (N / S / E / W)</h2>
                <div className="mt-4 space-y-2">
                  {(['North', 'South', 'East', 'West'] as const).map((dir) => (
                    <label
                      key={dir}
                      className="flex cursor-pointer items-center justify-between rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/60 px-3.5 py-2.5 text-sm"
                    >
                      <span>{dir}bound Corridor</span>
                      <input
                        type="checkbox"
                        checked={directions[dir]}
                        onChange={(e) => setDirections({ ...directions, [dir]: e.target.checked })}
                        className="h-4 w-4 accent-[#477A35]"
                      />
                    </label>
                  ))}
                </div>
              </div>
              <div className="h-[420px] lg:col-span-2">
                <CityDigitalTwin3D
                  showCongestion
                  showRoutes={false}
                  showEmissions={false}
                  showHotspots={false}
                  activeIntersection={activeIntersection}
                  onSelectIntersection={setActiveIntersection}
                />
              </div>
            </div>
          )}

          {/* SCREEN 6 — DATA ENGINEERING PIPELINE */}
          {screen === 'pipeline' && (
            <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-6 shadow-sm">
              <h2 className="text-lg font-bold text-[#292820]">Data Engineering Pipeline</h2>
              <div className="mt-5 grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
                {[
                  '1. Traffic APIs / Cameras / IoT',
                  '2. Data Ingestion (JSON/CSV/GeoJSON)',
                  '3. Validation & Cleaning',
                  '4. UTC & Metric Normalization',
                  '5. Geographical Map Matching',
                  '6. Feature Engineering',
                  '7. PostgreSQL / PostGIS Storage',
                  '8. AI Models & WebSocket Stream',
                ].map((stage) => (
                  <div key={stage} className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/70 p-4">
                    <div className="flex items-center gap-2 text-xs font-bold text-[#477A35]">
                      <CheckCircle2 className="h-4 w-4" /> Healthy
                    </div>
                    <div className="mt-2 text-sm font-semibold text-[#292820]">{stage}</div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* SCREEN 7 — MODEL 1: TRAFFIC INTELLIGENCE */}
          {screen === 'model1' && (
            <div className="space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-5 shadow-sm">
                <div>
                  <h2 className="text-lg font-bold text-[#292820]">Model 1: Traffic Intelligence & Route Optimization</h2>
                  <p className="text-xs text-[#512A0C]/75">
                    Direction-wise counts, speed, queue length, bottleneck detection, and shortest-path routing.
                  </p>
                </div>
                <div className="flex items-center gap-2">
                  {(['Dijkstra', 'A*'] as const).map((algo) => (
                    <button
                      key={algo}
                      onClick={() => setRouteAlgo(algo)}
                      className={`rounded-xl px-4 py-2 text-xs font-semibold transition ${
                        routeAlgo === algo
                          ? 'bg-[#512A0C] text-white'
                          : 'border border-[#E9DCC9] bg-[#F8F2E8] text-[#292820]'
                      }`}
                    >
                      {algo} Algorithm
                    </button>
                  ))}
                </div>
              </div>
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
                <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-4">
                  <div className="text-xs text-[#512A0C]/75">Optimal Route ({routeAlgo})</div>
                  <div className="mt-1 flex items-center gap-1.5 font-bold text-[#477A35]">
                    <Navigation className="h-4 w-4" /> North → East (12.4 min)
                  </div>
                </div>
                <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-4">
                  <div className="text-xs text-[#512A0C]/75">Detected Bottleneck</div>
                  <div className="mt-1 font-bold text-red-700">Madhapur Main (Queue: 26)</div>
                </div>
                <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-4">
                  <div className="text-xs text-[#512A0C]/75">PPO RL Signal Control</div>
                  <div className="mt-1 font-bold text-[#34451B]">Active • +35% Throughput</div>
                </div>
              </div>
            </div>
          )}

          {/* SCREEN 8 — MODEL 2: ENVIRONMENTAL INTELLIGENCE */}
          {screen === 'model2' && (
            <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <h2 className="text-lg font-bold text-[#292820]">Model 2: Environmental Intelligence</h2>
                <span className="flex items-center gap-1.5 rounded-full bg-[#477A35]/15 px-3 py-1 text-xs font-semibold text-[#477A35]">
                  <ShieldCheck className="h-4 w-4" /> Estimated vs Measured Separated
                </span>
              </div>
              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-4">
                {[
                  { label: 'CO2 (Estimated)', val: '185 g/km' },
                  { label: 'NOx (Estimated)', val: '42.0 mg/km' },
                  { label: 'PM2.5 (Estimated)', val: '3.1 mg/km' },
                  { label: 'Recommended Sensor', val: 'Madhapur Main' },
                ].map((m) => (
                  <div key={m.label} className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/60 p-4">
                    <div className="text-xs text-[#512A0C]/75">{m.label}</div>
                    <div className="mt-1 text-lg font-bold text-[#292820]">{m.val}</div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* SCREEN 9 — LIVE 3D CITY MONITORING */}
          {screen === 'city3d' && (
            <div className="h-[520px]">
              <CityDigitalTwin3D
                showCongestion
                showRoutes
                showEmissions
                showHotspots
                activeIntersection={activeIntersection}
                onSelectIntersection={setActiveIntersection}
              />
            </div>
          )}

          {/* SCREEN 10 — ANALYTICS AND REPORTS */}
          {screen === 'analytics' && (
            <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <h2 className="text-lg font-bold text-[#292820]">Analytics & Reports</h2>
                <button
                  onClick={() => window.print()}
                  className="flex items-center gap-1.5 rounded-xl bg-[#512A0C] px-4 py-2 text-xs font-semibold text-white hover:bg-[#34451B]"
                >
                  <Download className="h-4 w-4" /> Download PDF Report
                </button>
              </div>
              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/50 p-4">
                  <div className="text-xs font-bold text-[#512A0C]">N / S / E / W Traffic Comparison</div>
                  <p className="mt-2 text-sm">North: 1,240 veh/h • South: 980 veh/h • East: 1,410 veh/h • West: 860 veh/h</p>
                </div>
                <div className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/50 p-4">
                  <div className="text-xs font-bold text-[#477A35]">Environmental Impact</div>
                  <p className="mt-2 text-sm">CO2 reduced by 28% and NOx by 19% after PPO signal optimization.</p>
                </div>
              </div>
            </div>
          )}

          {/* SCREEN 11 — CLIENT PORTAL */}
          {screen === 'client_portal' && (
            <div className="rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] p-6 shadow-sm">
              <h2 className="text-lg font-bold text-[#292820]">Client / Stakeholder Portal</h2>
              <p className="mt-1 text-xs text-[#512A0C]/75">
                Authorized study areas, historical performance comparisons, and actionable recommendations.
              </p>
              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/60 p-4">
                  <div className="text-xs font-bold text-[#477A35]">Assigned Study Area</div>
                  <div className="mt-1 font-semibold">Hyderabad — HITEC City & Madhapur Corridor</div>
                </div>
                <div className="rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/60 p-4">
                  <div className="text-xs font-bold text-[#512A0C]">Key Recommendation</div>
                  <div className="mt-1 text-sm">Deploy 1 additional PM2.5/NOx sensor at Madhapur Main.</div>
                </div>
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

export default App
