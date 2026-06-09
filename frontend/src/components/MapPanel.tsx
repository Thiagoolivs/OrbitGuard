import { useEffect } from "react";
import { MapContainer, TileLayer, CircleMarker, Tooltip, useMap } from "react-leaflet";
import type { MonitoringSnapshot } from "../types";
import { riskColor } from "../lib/risk";

interface MapPanelProps {
  snapshots: MonitoringSnapshot[];
  selectedId: number | null;
  onSelect: (id: number) => void;
}

// Centro aproximado do Brasil
const BRAZIL_CENTER: [number, number] = [-14.235, -51.9253];

function FlyToSelected({
  snapshots,
  selectedId,
}: {
  snapshots: MonitoringSnapshot[];
  selectedId: number | null;
}) {
  const map = useMap();
  useEffect(() => {
    const target = snapshots.find((s) => s.region_id === selectedId);
    if (target) {
      map.flyTo([target.latitude, target.longitude], 6, { duration: 1 });
    }
  }, [selectedId, snapshots, map]);
  return null;
}

export function MapPanel({ snapshots, selectedId, onSelect }: MapPanelProps) {
  return (
    <div className="h-full overflow-hidden rounded-xl border border-space-600 shadow-glow">
      <MapContainer
        center={BRAZIL_CENTER}
        zoom={4}
        className="h-full w-full"
        scrollWheelZoom
      >
        {/* Tiles em tema escuro (CartoDB Dark Matter) */}
        <TileLayer
          attribution='&copy; OpenStreetMap &copy; CARTO'
          url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
        />

        {snapshots.map((s) => {
          const color = riskColor[s.risk_level];
          const selected = s.region_id === selectedId;
          return (
            <CircleMarker
              key={s.region_id}
              center={[s.latitude, s.longitude]}
              radius={selected ? 16 : 11}
              pathOptions={{
                color,
                fillColor: color,
                fillOpacity: 0.55,
                weight: selected ? 3 : 2,
              }}
              eventHandlers={{ click: () => onSelect(s.region_id) }}
            >
              <Tooltip direction="top" offset={[0, -8]}>
                <div className="text-xs">
                  <strong>{s.region_name}</strong>
                  <br />
                  {s.temperature.toFixed(0)}°C · {s.humidity.toFixed(0)}% ·{" "}
                  <span style={{ color }}>{s.risk_level}</span>
                </div>
              </Tooltip>
            </CircleMarker>
          );
        })}

        <FlyToSelected snapshots={snapshots} selectedId={selectedId} />
      </MapContainer>
    </div>
  );
}
