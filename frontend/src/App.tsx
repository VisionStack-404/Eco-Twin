import { useEffect, useState } from 'react'
import {
  Activity,
  BarChart3,
  Building2,
  CheckCircle2,
  CloudFog,
  CreditCard,
  Download,
  FileText,
  Globe,
  LayoutDashboard,
  LogOut,
  MapPin,
  Play,
  Radio,
  Settings,
  Shield,
  Sliders,
  UserCheck,
} from 'lucide-react'
import { CityDigitalTwin3D } from './components/CityDigitalTwin3D'
import { fetchHealth, ingestSampleObservation } from './services/api'

type AuthStep = 'login' | 'role' | 'plan' | 'payment' | 'app'
type NavTab = 'dashboard' | 'simulation' | 'city3d' | 'analytics' | 'environment' | 'billing'

export function App() {
  const [step, setStep] = useState<AuthStep>('login')
  const [navTab, setNavTab] = useState<NavTab>('dashboard')
  const [selectedRole, setSelectedRole] = useState<'Employer' | 'Vendor' | 'Stakeholder'>('Employer')
  const [selectedPlan, setSelectedPlan] = useState<'Basic' | 'Pro' | 'Enterprise'>('Pro')
  const [backendOnline, setBackendOnline] = useState(false)
  const [activeIntersection, setActiveIntersection] = useState('INT-01')
  const [simRunning, setSimRunning] = useState(false)
  const [ingestMsg, setIngestMsg] = useState<string | null>(null)

  useEffect(() => {
    fetchHealth()
      .then(() => setBackendOnline(true))
      .catch(() => setBackendOnline(false))
  }, [])

  const handleIngest = async () => {
    try {
      const res = await ingestSampleObservation()
      setIngestMsg(`Ingested ${res.accepted} observation (quality ${res.quality_scores[0]})`)
    } catch {
      setIngestMsg('Backend offline — run: uvicorn app.main:app --app-dir backend --port 8000')
    }
  }

  // 1. Login / Sign Up
  if (step === 'login') {
    return (
      <div className="flex min-h-screen items-center justify-center bg-gradient-to-br from-slate-950 via-emerald-950/30 to-slate-950 p-4">
        <div className="w-full max-w-md rounded-2xl border border-emerald-500/20 bg-slate-900/90 p-8 shadow-2xl backdrop-blur-md">
          <div className="mb-6 flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-500/20 text-emerald-400">
              <Activity className="h-6 w-6" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-white">EcoTwin</h1>
              <p className="text-xs text-emerald-300">Smart Traffic. Greener Tomorrow.</p>
            </div>
          </div>
          <div className="space-y-4">
            <div>
              <label className="mb-1 block text-xs text-slate-400">Email Address</label>
              <input
                type="email"
                defaultValue="varun@ecotwin.ai"
                className="w-full rounded-xl border border-slate-700 bg-slate-950 px-3.5 py-2.5 text-sm text-white outline-none focus:border-emerald-500"
              />
            </div>
            <div>
              <label className="mb-1 block text-xs text-slate-400">Password</label>
              <input
                type="password"
                defaultValue="••••••••••"
                className="w-full rounded-xl border border-slate-700 bg-slate-950 px-3.5 py-2.5 text-sm text-white outline-none focus:border-emerald-500"
              />
            </div>
            <button
              onClick={() => setStep('role')}
              className="w-full rounded-xl bg-emerald-500 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-emerald-400"
            >
              Login to EcoTwin
            </button>
            <button
              onClick={() => setStep('app')}
              className="w-full rounded-xl border border-slate-700 py-2 text-xs text-slate-300 hover:bg-slate-800"
            >
              Skip Onboarding → Go to Dashboard
            </button>
          </div>
        </div>
      </div>
    )
  }

  // 2. Select Role
  if (step === 'role') {
    const roles = [
      { id: 'Employer', title: 'Employer', sub: 'Operations Team', icon: Building2 },
      { id: 'Vendor', title: 'Vendor', sub: 'Data / Sensor Provider', icon: UserCheck },
      { id: 'Stakeholder', title: 'Stakeholder', sub: 'View & Analyze', icon: Globe },
    ] as const
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-950 p-4">
        <div className="w-full max-w-2xl rounded-2xl border border-slate-800 bg-slate-900/90 p-8 shadow-2xl">
          <h2 className="text-center text-2xl font-bold text-white">Choose Your Role</h2>
          <p className="mt-1 text-center text-sm text-slate-400">Get personalized access to EcoTwin</p>
          <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
            {roles.map((r) => {
              const Icon = r.icon
              const active = selectedRole === r.id
              return (
                <button
                  key={r.id}
                  onClick={() => setSelectedRole(r.id)}
                  className={`flex flex-col items-center rounded-2xl border p-6 text-center transition ${
                    active
                      ? 'border-emerald-500 bg-emerald-500/10'
                      : 'border-slate-800 bg-slate-950/60 hover:border-slate-700'
                  }`}
                >
                  <Icon className={`h-8 w-8 ${active ? 'text-emerald-400' : 'text-slate-400'}`} />
                  <div className="mt-3 font-semibold text-white">{r.title}</div>
                  <div className="mt-1 text-xs text-slate-400">{r.sub}</div>
                </button>
              )
            })}
          </div>
          <div className="mt-6 flex justify-center">
            <button
              onClick={() => setStep('plan')}
              className="rounded-xl bg-emerald-500 px-8 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
            >
              Continue →
            </button>
          </div>
        </div>
      </div>
    )
  }

  // 3. Subscription Plan
  if (step === 'plan') {
    const plans = [
      { id: 'Basic', price: '$49 / month', features: ['Live Dashboard', 'Basic Reports', 'API Access'] },
      { id: 'Pro', price: '$99 / month', popular: true, features: ['Advanced Analytics', '3D Maps', 'Priority Support'] },
      { id: 'Enterprise', price: 'Custom', features: ['Dedicated Support', 'Custom APIs', 'SLA Guarantee'] },
    ] as const
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-950 p-4">
        <div className="w-full max-w-3xl rounded-2xl border border-slate-800 bg-slate-900/90 p-8 shadow-2xl">
          <h2 className="text-center text-2xl font-bold text-white">Choose a Plan</h2>
          <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
            {plans.map((p) => {
              const active = selectedPlan === p.id
              return (
                <button
                  key={p.id}
                  onClick={() => setSelectedPlan(p.id)}
                  className={`relative flex flex-col rounded-2xl border p-5 text-left transition ${
                    active ? 'border-emerald-500 bg-emerald-500/10' : 'border-slate-800 bg-slate-950/60'
                  }`}
                >
                  {'popular' in p && p.popular && (
                    <span className="mb-2 w-fit rounded-full bg-emerald-500 px-2.5 py-0.5 text-[10px] font-bold text-slate-950">
                      Most Popular
                    </span>
                  )}
                  <div className="text-lg font-bold text-white">{p.id}</div>
                  <div className="mt-1 text-xl font-extrabold text-emerald-400">{p.price}</div>
                  <ul className="mt-4 space-y-2 text-xs text-slate-300">
                    {p.features.map((f) => (
                      <li key={f} className="flex items-center gap-1.5">
                        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400" /> {f}
                      </li>
                    ))}
                  </ul>
                </button>
              )
            })}
          </div>
          <div className="mt-6 flex justify-center">
            <button
              onClick={() => setStep('payment')}
              className="rounded-xl bg-emerald-500 px-8 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
            >
              Subscribe & Pay →
            </button>
          </div>
        </div>
      </div>
    )
  }

  // 4. Payment & Invoice
  if (step === 'payment') {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-950 p-4">
        <div className="w-full max-w-md rounded-2xl border border-slate-800 bg-slate-900/90 p-8 shadow-2xl">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-bold text-white">Secure Payment</h2>
            <Shield className="h-6 w-6 text-emerald-400" />
          </div>
          <p className="mt-1 text-xs text-slate-400">Plan: {selectedPlan} • No raw card details stored</p>
          <div className="mt-5 space-y-2 text-sm">
            {['Credit / Debit Card', 'UPI', 'Net Banking', 'Wallets'].map((m, idx) => (
              <label key={m} className="flex items-center gap-3 rounded-xl border border-slate-800 bg-slate-950/60 px-4 py-3">
                <input type="radio" name="pay" defaultChecked={idx === 0} className="accent-emerald-500" />
                <span>{m}</span>
              </label>
            ))}
          </div>
          <div className="mt-6 flex items-center justify-between border-t border-slate-800 pt-4">
            <span className="text-sm text-slate-400">Amount: <strong className="text-white">$99.00</strong></span>
            <button
              onClick={() => setStep('app')}
              className="rounded-xl bg-emerald-500 px-6 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
            >
              Pay Now →
            </button>
          </div>
        </div>
      </div>
    )
  }

  // 5–10. Main Application Shell
  const navItems: { id: NavTab; label: string; icon: typeof LayoutDashboard }[] = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'simulation', label: 'Simulation Setup', icon: Sliders },
    { id: 'city3d', label: '3D City View', icon: MapPin },
    { id: 'analytics', label: 'Analysis & Reports', icon: BarChart3 },
    { id: 'environment', label: 'Environmental', icon: CloudFog },
    { id: 'billing', label: 'Billing & Invoice', icon: CreditCard },
  ]

  return (
    <div className="flex min-h-screen bg-slate-950 text-slate-100">
      {/* Sidebar */}
      <aside className="flex w-60 flex-col border-r border-slate-800 bg-slate-900/70 p-4">
        <div className="mb-6 flex items-center gap-2.5 px-2">
          <Activity className="h-6 w-6 text-emerald-400" />
          <div>
            <div className="font-bold text-white">EcoTwin</div>
            <div className="text-[11px] text-slate-400">{selectedRole} • {selectedPlan}</div>
          </div>
        </div>
        <nav className="flex-1 space-y-1">
          {navItems.map((item) => {
            const Icon = item.icon
            const active = navTab === item.id
            return (
              <button
                key={item.id}
                onClick={() => setNavTab(item.id)}
                className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-sm transition ${
                  active
                    ? 'bg-emerald-500/15 font-semibold text-emerald-400'
                    : 'text-slate-300 hover:bg-slate-800/60'
                }`}
              >
                <Icon className="h-4 w-4" />
                {item.label}
              </button>
            )
          })}
        </nav>
        <button
          onClick={() => setStep('login')}
          className="flex items-center gap-2 rounded-xl px-3 py-2 text-xs text-slate-400 hover:bg-slate-800 hover:text-white"
        >
          <LogOut className="h-4 w-4" /> Logout
        </button>
      </aside>

      {/* Main Content */}
      <div className="flex flex-1 flex-col">
        <header className="flex items-center justify-between border-b border-slate-800 bg-slate-900/40 px-6 py-3">
          <div>
            <h1 className="text-base font-bold text-white">Welcome, Varun!</h1>
            <p className="text-xs text-slate-400">Your Smart City Control Center</p>
          </div>
          <div className="flex items-center gap-3">
            <span className="flex items-center gap-1.5 rounded-full border border-slate-700 bg-slate-900 px-3 py-1 text-xs">
              <Radio className={`h-3.5 w-3.5 ${backendOnline ? 'text-emerald-400' : 'text-amber-400'}`} />
              {backendOnline ? 'FastAPI Live' : 'API Standby'}
            </span>
            <button
              onClick={handleIngest}
              className="rounded-xl bg-emerald-500 px-3.5 py-1.5 text-xs font-semibold text-slate-950 hover:bg-emerald-400"
            >
              Ingest Sample
            </button>
          </div>
        </header>

        <main className="flex-1 space-y-4 p-6">
          {ingestMsg && (
            <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-2 text-xs text-emerald-300">
              {ingestMsg}
            </div>
          )}

          {navTab === 'dashboard' && (
            <>
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
                <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
                  <div className="text-xs text-slate-400">Traffic Status</div>
                  <div className="mt-1 text-2xl font-bold text-emerald-400">Live</div>
                </div>
                <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
                  <div className="text-xs text-slate-400">CO2 Reduction</div>
                  <div className="mt-1 text-2xl font-bold text-sky-400">-28%</div>
                </div>
                <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
                  <div className="text-xs text-slate-400">Signal Efficiency</div>
                  <div className="mt-1 text-2xl font-bold text-amber-300">+35%</div>
                </div>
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
            </>
          )}

          {navTab === 'simulation' && (
            <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
              <h2 className="text-lg font-bold text-white">Simulation Setup (SUMO / TraCI)</h2>
              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-3">
                <div className="rounded-xl bg-slate-950/60 p-4">
                  <div className="text-xs text-slate-400">Simulation Mode</div>
                  <div className="mt-1 font-semibold text-white">Real-Time TraCI</div>
                </div>
                <div className="rounded-xl bg-slate-950/60 p-4">
                  <div className="text-xs text-slate-400">Duration</div>
                  <div className="mt-1 font-semibold text-white">30 min</div>
                </div>
                <div className="rounded-xl bg-slate-950/60 p-4">
                  <div className="text-xs text-slate-400">Objectives</div>
                  <div className="mt-1 font-semibold text-emerald-400">Optimize Routes & Emissions</div>
                </div>
              </div>
              <button
                onClick={() => setSimRunning(!simRunning)}
                className="mt-5 flex items-center gap-2 rounded-xl bg-emerald-500 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
              >
                <Play className="h-4 w-4" />
                {simRunning ? 'Simulation Running...' : 'Run Simulation'}
              </button>
            </div>
          )}

          {navTab === 'city3d' && (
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

          {navTab === 'analytics' && (
            <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
              <div className="flex items-center justify-between">
                <h2 className="text-lg font-bold text-white">Analysis & Reports</h2>
                <button className="flex items-center gap-1.5 rounded-xl border border-slate-700 px-3 py-1.5 text-xs text-slate-200 hover:bg-slate-800">
                  <Download className="h-3.5 w-3.5" /> Download Report
                </button>
              </div>
              <ul className="mt-4 space-y-2 text-sm text-slate-300">
                <li>• Optimal Route: North → East (12 min)</li>
                <li>• CO2 Reduced by 28% with PPO Signal Control</li>
                <li>• Smooth Traffic Flow across {activeIntersection}</li>
              </ul>
            </div>
          )}

          {navTab === 'environment' && (
            <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
              <h2 className="text-lg font-bold text-white">Environmental Monitoring</h2>
              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl bg-slate-950/60 p-5">
                  <div className="text-xs text-slate-400">Air Quality Index</div>
                  <div className="mt-1 text-3xl font-extrabold text-emerald-400">72 (Good)</div>
                  <div className="mt-1 text-xs text-slate-400">Top Hotspot: Central District</div>
                </div>
                <div className="rounded-xl bg-slate-950/60 p-5">
                  <div className="text-xs text-slate-400">Model 2 Methodology</div>
                  <div className="mt-1 text-lg font-bold text-amber-300">COPERT-v5</div>
                  <div className="mt-1 text-xs text-slate-400">CO2, NOx, PM2.5 & PM10 separated from sensor observations</div>
                </div>
              </div>
            </div>
          )}

          {navTab === 'billing' && (
            <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
              <div className="flex items-center gap-2 text-emerald-400">
                <CheckCircle2 className="h-5 w-5" />
                <h2 className="text-lg font-bold text-white">Billing & Subscription</h2>
              </div>
              <div className="mt-4 space-y-2 text-sm text-slate-300">
                <div>Invoice: <strong className="text-white">#INV-20261223</strong></div>
                <div>Current Plan: <strong className="text-emerald-400">{selectedPlan} Plan (Active)</strong></div>
                <div>Amount: <strong className="text-white">$99.00</strong></div>
              </div>
              <button className="mt-4 flex items-center gap-1.5 rounded-xl bg-slate-800 px-4 py-2 text-xs font-semibold text-white hover:bg-slate-700">
                <FileText className="h-4 w-4" /> Download Invoice
              </button>
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

export default App
