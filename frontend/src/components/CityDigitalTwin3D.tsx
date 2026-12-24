import React from 'react'

interface CityDigitalTwin3DProps {
  showCongestion: boolean
  showRoutes: boolean
  showEmissions: boolean
  showHotspots: boolean
  activeIntersection: string
  onSelectIntersection: (id: string) => void
}

const INTERSECTIONS = [
  { id: 'INT-01', name: 'HITEC City Junction', x: 240, y: 150, load: 'heavy', co2: 185 },
  { id: 'INT-02', name: 'Gachibowli Circle', x: 460, y: 130, load: 'moderate', co2: 132 },
  { id: 'INT-03', name: 'Madhapur Main', x: 320, y: 270, load: 'severe', co2: 224 },
  { id: 'INT-04', name: 'Jubilee Hills Checkpost', x: 540, y: 250, load: 'free_flow', co2: 94 },
]

export const CityDigitalTwin3D: React.FC<CityDigitalTwin3DProps> = ({
  showCongestion,
  showRoutes,
  showEmissions,
  showHotspots,
  activeIntersection,
  onSelectIntersection,
}) => {
  return (
    <div className="relative h-full w-full overflow-hidden rounded-2xl border border-slate-800/80 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 shadow-2xl">
      {/* Subtle 3D perspective grid */}
      <div
        className="pointer-events-none absolute inset-0 opacity-20"
        style={{
          backgroundImage:
            'linear-gradient(to right, #334155 1px, transparent 1px), linear-gradient(to bottom, #334155 1px, transparent 1px)',
          backgroundSize: '40px 40px',
          transform: 'perspective(900px) rotateX(38deg) scale(1.25)',
          transformOrigin: 'center 65%',
        }}
      />

      {/* Top-left HUD badge */}
      <div className="absolute left-4 top-4 z-10 flex items-center gap-2 rounded-xl border border-slate-700/70 bg-slate-900/80 px-3 py-1.5 text-xs backdrop-blur-md">
        <span className="h-2 w-2 animate-pulse rounded-full bg-emerald-400" />
        <span className="font-medium text-slate-200">3D Urban Digital Twin Viewport</span>
        <span className="text-slate-400">• EPSG:4326</span>
      </div>

      {/* Interactive SVG Isometric Network */}
      <svg viewBox="0 0 760 400" className="relative z-0 h-full w-full select-none">
        <defs>
          <filter id="glow">
            <feGaussianBlur stdDeviation="4" result="coloredBlur" />
            <feMerge>
              <feMergeNode in="coloredBlur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        {/* Road Corridors */}
        <g strokeLinecap="round" fill="none">
          <path
            d="M 100 180 L 240 150 L 460 130 L 660 115"
            stroke={showCongestion ? '#f59e0b' : '#334155'}
            strokeWidth="10"
            strokeOpacity="0.8"
          />
          <path
            d="M 140 310 L 320 270 L 540 250 L 680 235"
            stroke={showCongestion ? '#ef4444' : '#334155'}
            strokeWidth="10"
            strokeOpacity="0.8"
          />
          <path
            d="M 240 150 L 320 270"
            stroke={showCongestion ? '#ef4444' : '#334155'}
            strokeWidth="8"
          />
          <path
            d="M 460 130 L 540 250"
            stroke={showCongestion ? '#10b981' : '#334155'}
            strokeWidth="8"
          />
        </g>

        {/* Optimized Route Overlay */}
        {showRoutes && (
          <path
            d="M 100 180 L 240 150 L 460 130 L 540 250 L 680 235"
            fill="none"
            stroke="#38bdf8"
            strokeWidth="4"
            strokeDasharray="10 6"
            filter="url(#glow)"
          />
        )}

        {/* Emission Heatmap & Hotspots */}
        {INTERSECTIONS.map((node) => (
          <g key={node.id}>
            {showEmissions && (
              <circle
                cx={node.x}
                cy={node.y}
                r={node.co2 / 4}
                fill={node.co2 > 180 ? '#ef4444' : node.co2 > 120 ? '#f59e0b' : '#10b981'}
                fillOpacity="0.16"
              />
            )}
            {showHotspots && node.co2 > 180 && (
              <circle
                cx={node.x}
                cy={node.y}
                r="26"
                fill="none"
                stroke="#f43f5e"
                strokeWidth="2"
                strokeDasharray="4 4"
              />
            )}

            {/* 3D-style Node Marker */}
            <g
              className="cursor-pointer transition-transform hover:scale-110"
              onClick={() => onSelectIntersection(node.id)}
            >
              <circle
                cx={node.x}
                cy={node.y}
                r={activeIntersection === node.id ? 13 : 9}
                fill={activeIntersection === node.id ? '#10b981' : '#0f172a'}
                stroke="#34d399"
                strokeWidth="2.5"
              />
              <text
                x={node.x}
                y={node.y - 18}
                textAnchor="middle"
                className="fill-slate-200 text-[11px] font-semibold"
              >
                {node.name}
              </text>
            </g>
          </g>
        ))}
      </svg>

      {/* Bottom Legend */}
      <div className="absolute bottom-4 left-4 right-4 z-10 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-slate-800 bg-slate-900/85 px-4 py-2 text-xs text-slate-300 backdrop-blur-md">
        <div className="flex items-center gap-4">
          <span className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-emerald-400" /> Free Flow
          </span>
          <span className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-amber-400" /> Moderate
          </span>
          <span className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-rose-500" /> Severe / Hotspot
          </span>
          <span className="flex items-center gap-1.5">
            <span className="h-0.5 w-4 bg-sky-400" /> PPO Optimized Route
          </span>
        </div>
        <span className="text-slate-400">Click any intersection to inspect Model 1 & Model 2 telemetry</span>
      </div>
    </div>
  )
}
