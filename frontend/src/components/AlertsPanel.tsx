import type { Alert } from "../types";

interface AlertsPanelProps {
  alerts: Alert[];
  regionName?: string;
}

const severityClass: Record<Alert["severity"], string> = {
  info: "border-accent-cyan/30 bg-accent-cyan/5 text-slate-200",
  warning: "border-risk-medium/40 bg-risk-medium/10 text-risk-medium",
  critical: "border-risk-high/50 bg-risk-high/10 text-risk-high pulse-critical",
};

export function AlertsPanel({ alerts, regionName }: AlertsPanelProps) {
  return (
    <div className="rounded-xl border border-space-600 bg-space-700/40 p-5">
      <div className="mb-3 flex items-center justify-between">
        <h3 className="text-sm font-semibold uppercase tracking-wider text-slate-300">
          Alertas
        </h3>
        {regionName && (
          <span className="text-xs text-slate-500">{regionName}</span>
        )}
      </div>

      <div className="flex flex-col gap-2">
        {alerts.length === 0 && (
          <p className="text-sm text-slate-500">Nenhum alerta ativo.</p>
        )}
        {alerts.map((alert, i) => (
          <div
            key={i}
            className={`flex items-center gap-3 rounded-lg border px-4 py-3 text-sm ${severityClass[alert.severity]}`}
          >
            <span className="text-lg">{alert.icon}</span>
            <span className="font-medium">{alert.message}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
