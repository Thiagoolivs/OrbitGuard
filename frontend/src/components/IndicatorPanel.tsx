import type { MonitoringSnapshot } from "../types";
import { riskBadgeClass } from "../lib/risk";
import { RiskGauge } from "./RiskGauge";

interface IndicatorPanelProps {
  snapshot: MonitoringSnapshot | null;
}

function Metric({
  label,
  value,
  unit,
}: {
  label: string;
  value: string | number;
  unit?: string;
}) {
  return (
    <div className="rounded-lg border border-space-600 bg-space-800 p-4">
      <p className="text-[10px] uppercase tracking-wider text-slate-500">
        {label}
      </p>
      <p className="mt-1 font-mono text-2xl font-bold text-white">
        {value}
        {unit && <span className="ml-1 text-base text-slate-400">{unit}</span>}
      </p>
    </div>
  );
}

export function IndicatorPanel({ snapshot }: IndicatorPanelProps) {
  if (!snapshot) {
    return (
      <div className="flex h-full items-center justify-center rounded-xl border border-space-600 bg-space-800 p-6 text-slate-500">
        Selecione uma região no mapa.
      </div>
    );
  }

  return (
    <div className="rounded-xl border border-space-600 bg-space-700/40 p-5">
      <div className="mb-4 flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold text-white">
            {snapshot.region_name}
          </h2>
          <p className="text-xs text-slate-400">{snapshot.state} · Brasil</p>
        </div>
        <span
          className={`rounded-full border px-3 py-1 text-xs font-semibold ${riskBadgeClass[snapshot.risk_level]}`}
        >
          {snapshot.status_label}
        </span>
      </div>

      <div className="flex flex-col items-center gap-6 sm:flex-row sm:items-stretch">
        <div className="flex items-center justify-center">
          <RiskGauge score={snapshot.risk_score} level={snapshot.risk_level} />
        </div>

        <div className="grid flex-1 grid-cols-2 gap-3">
          <Metric
            label="Temperatura"
            value={snapshot.temperature.toFixed(1)}
            unit="°C"
          />
          <Metric label="Umidade" value={snapshot.humidity.toFixed(0)} unit="%" />
          <Metric
            label="Vento"
            value={snapshot.wind_speed?.toFixed(0) ?? "—"}
            unit="km/h"
          />
          <Metric label="Risco" value={snapshot.risk_level} />
        </div>
      </div>
    </div>
  );
}
