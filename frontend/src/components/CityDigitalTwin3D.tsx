import React, { useState } from 'react'

interface CityDigitalTwin3DProps {
  showCongestion: boolean
  showRoutes: boolean
  showEmissions: boolean
  showHotspots: boolean
  activeIntersection: string
  onSelectIntersection: (id: string) => void
}

const INTERSECTIONS = [
  { id: 'INT-01', name: 'HITEC City Junction', x: 240, y: 145, load: 'High', speed: 28, queue: 18, co2: 185 },
  { id: 'INT-02', name: 'Gachibowli Circle', x: 470, y: 130, load: 'Moderate', speed: 38, queue: 9, co2: 132 },
  { id: 'INT-03', name: 'Madhapur Main', x: 315, y: 270, load: 'Severe', speed: 19, queue: 26, co2: 224 },
  { id: 'INT-04', name: 'Jubilee Hills Checkpost', x: 545, y: 250, load: 'Free Flow', speed: 48, queue: 4, co2: 94 },
]

export const CityDigitalTwin3D: React.FC<CityDigitalTwin3DProps> = ({
  showCongestion,
  showRoutes,
  showEmissions,
  showHotspots,
  activeIntersection,
  onSelectIntersection,
}) => {
  const [viewMode, setViewMode] = useState<'3D' | '2D'>('3D')
  const selected = INTERSECTIONS.find((i) => i.id === activeIntersection) ?? INTERSECTIONS[0]

  return (
    <div className="relative h-full w-full overflow-hidden rounded-2xl border border-[#E9DCC9] bg-[#FFFFFF] shadow-sm">
      {/* Top-left HUD */}
      <div className="absolute left-4 top-4 z-10 flex items-center gap-2 rounded-xl border border-[#E9DCC9] bg-[#F8F2E8]/95 px-3 py-1.5 text-xs text-[#292820]">
        <span className="h-2 w-2 rounded-full bg-[#477A35]" />
        <span className="font-semibold">Live City Map</span>
        <span className="text-[#512A0C]/70">• EPSG:4326</span>
      </div>

      {/* 2D / 3D Toggle */}
      <div className="absolute right-4 top-4 z-10 flex overflow-hidden rounded-xl border border-[#E9DCC9] bg-[#F8F2E8] text-xs font-semibold">
        {(['2D', '3D'] as const).map((m) => (
          <button
            key={m}
            onClick={() => setViewMode(m)}
            className={`px-3 py-1.5 transition ${
              viewMode === m ? 'bg-[#512A0C] text-white' : 'text-[#292820] hover:bg-[#E9DCC9]'
            }`}
          >
            {m}
          </button>
        ))}
      </div>

      {/* Geographical Road Network */}
      <div
        className="h-full w-full transition-transform duration-300"
        style={{
          transform: viewMode === '3D' ? 'perspective(900px) rotateX(22deg) scale(1.04)' : 'none',
        }}
      >
        <svg viewBox="0 0 760 390" className="h-full w-full select-none bg-[#F8F2E8]/50">
          {/* City Blocks */}
          <rect x="70" y="60" width="130" height="70" rx="8" fill="#E9DCC9" fillOpacity="0.45" />
          <rect x="280" y="55" width="150" height="65" rx="8" fill="#E9DCC9" fillOpacity="0.45" />
          <rect x="515" y="60" width="150" height="60" rx="8" fill="#E9DCC9" fillOpacity="0.45" />
          <rect x="90" y="210" width="170" height="80" rx="8" fill="#E9DCC9" fillOpacity="0.45" />
          <rect x="370" y="185" width="130" height="75" rx="8" fill="#E9DCC9" fillOpacity="0.45" />

          {/* Road Corridors */}
          <g strokeLinecap="round" fill="none">
            <path
              d="M 80 175 L 240 145 L 470 130 L 675 115"
              stroke={showCongestion ? '#d97706' : '#94a3b8'}
              strokeWidth="12"
            />
            <path
              d="M 120 310 L 315 270 L 545 250 L 690 235"
              stroke={showCongestion ? '#dc2626' : '#94a3b8'}
              strokeWidth="12"
            />
            <path
              d="M 240 145 L 315 270"
              stroke={showCongestion ? '#dc2626' : '#94a3b8'}
              strokeWidth="9"
            />
            <path
              d="M 470 130 L 545 250"
              stroke={showCongestion ? '#477A35' : '#94a3b8'}
              strokeWidth="9"
            />
          </g>

          {/* Dijkstra / A* Optimal Route */}
          {showRoutes && (
            <path
              d="M 80 175 L 240 145 L 470 130 L 545 250 L 690 235"
              fill="none"
              stroke="#34451B"
              strokeWidth="4"
              strokeDasharray="10 6"
            />
          )}

          {/* Intersections & Emission Hotspots */}
          {INTERSECTIONS.map((node) => (
            <g key={node.id}>
              {showEmissions && (
                <circle
                  cx={node.x}
                  cy={node.y}
                  r={node.co2 / 4.5}
                  fill={node.co2 > 180 ? '#dc2626' : node.co2 > 120 ? '#d97706' : '#477A35'}
                  fillOpacity="0.18"
                />
              )}
              {showHotspots && node.co2 > 180 && (
                <circle
                  cx={node.x}
                  cy={node.y}
                  r="28"
                  fill="none"
                  stroke="#dc2626"
                  strokeWidth="2"
                  strokeDasharray="4 4"
                />
              )}
              <g className="cursor-pointer" onClick={() => onSelectIntersection(node.id)}>
                <circle
                  cx={node.x}
                  cy={node.y}
                  r={activeIntersection === node.id ? 12 : 9}
                  fill={activeIntersection === node.id ? '#512A0C' : '#FFFFFF'}
                  stroke="#477A35"
                  strokeWidth="3"
                />
                <text
                  x={node.x}
                  y={node.y - 16}
                  textAnchor="middle"
                  className="fill-[#292820] text-[11px] font-semibold"
                >
                  {node.name}
                </text>
              </g>
            </g>
          ))}
        </svg>
      </div>

      {/* Bottom Telemetry Bar */}
      <div className="absolute bottom-3 left-3 right-3 z-10 flex flex-wrap items-center justify-between gap-2 rounded-xl border border-[#E9DCC9] bg-[#FFFFFF]/95 px-4 py-2 text-xs text-[#292820]">
        <div className="flex items-center gap-4">
          <span className="font-semibold text-[#512A0C]">{selected.name}</span>
          <span>Density: <strong>{selected.load}</strong></span>
          <span>Avg Speed: <strong>{selected.speed} km/h</strong></span>
          <span>Queue: <strong>{selected.queue} vehicles</strong></span>
        </div>
        <div className="flex items-center gap-3 text-[11px]">
          <span className="flex items-center gap-1"><span className="h-2.5 w-2.5 rounded-full bg-[#477A35]" /> Low</span>
          <span className="flex items-center gap-1"><span className="h-2.5 w-2.5 rounded-full bg-amber-600" /> Moderate</span>
          <span className="flex items-center gap-1"><span className="h-2.5 w-2.5 rounded-full bg-red-600" /> High</span>
        </div>
      </div>
    </div>
  )
}
