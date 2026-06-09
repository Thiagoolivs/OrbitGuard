import { useEffect, useMemo, useState } from "react";
import { Header } from "./components/Header";
import { MapPanel } from "./components/MapPanel";
import { IndicatorPanel } from "./components/IndicatorPanel";
import { AlertsPanel } from "./components/AlertsPanel";
import { HistoryTable } from "./components/HistoryTable";
import { useMonitoring } from "./hooks/useMonitoring";

export default function App() {
  const { snapshots, history, loading, error, lastUpdate, refresh } =
    useMonitoring();
  const [selectedId, setSelectedId] = useState<number | null>(null);

  // Seleciona a primeira região assim que os dados chegam.
  useEffect(() => {
    if (selectedId === null && snapshots.length > 0) {
      setSelectedId(snapshots[0].region_id);
    }
  }, [snapshots, selectedId]);

  const selected = useMemo(
    () => snapshots.find((s) => s.region_id === selectedId) ?? null,
    [snapshots, selectedId]
  );

  // Resumo global do status da frota de regiões.
  const summary = useMemo(() => {
    const high = snapshots.filter((s) => s.risk_level === "ALTO").length;
    const medium = snapshots.filter((s) => s.risk_level === "MEDIO").length;
    return { total: snapshots.length, high, medium };
  }, [snapshots]);

  return (
    <div className="flex min-h-screen flex-col bg-space-900">
      <Header lastUpdate={lastUpdate} onRefresh={refresh} loading={loading} />

      {error && (
        <div className="border-b border-risk-high/40 bg-risk-high/10 px-6 py-2 text-sm text-risk-high">
          ⚠️ Falha de comunicação com o backend: {error}
        </div>
      )}

      <main className="flex-1 px-6 py-5">
        {/* Barra de status agregada */}
        <div className="mb-5 grid grid-cols-3 gap-4">
          <StatusCard label="Regiões monitoradas" value={summary.total} accent="cyan" />
          <StatusCard label="Em risco médio" value={summary.medium} accent="medium" />
          <StatusCard label="Em alto risco" value={summary.high} accent="high" />
        </div>

        <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
          {/* Coluna do mapa */}
          <div className="h-[460px] lg:h-auto lg:min-h-[520px]">
            <MapPanel
              snapshots={snapshots}
              selectedId={selectedId}
              onSelect={setSelectedId}
            />
          </div>

          {/* Coluna de indicadores + alertas */}
          <div className="flex flex-col gap-5">
            <IndicatorPanel snapshot={selected} />
            <AlertsPanel
              alerts={selected?.alerts ?? []}
              regionName={selected?.region_name}
            />
          </div>
        </div>

        {/* Histórico */}
        <div className="mt-5">
          <HistoryTable rows={history} />
        </div>
      </main>

      <footer className="border-t border-space-600 px-6 py-3 text-center text-xs text-slate-600">
        OrbitGuard AI · MVP acadêmico · Dados: Open-Meteo · Motor de risco:
        regras (evoluível para ML)
      </footer>
    </div>
  );
}

function StatusCard({
  label,
  value,
  accent,
}: {
  label: string;
  value: number;
  accent: "cyan" | "medium" | "high";
}) {
  const accentClass = {
    cyan: "text-accent-cyan",
    medium: "text-risk-medium",
    high: "text-risk-high",
  }[accent];

  return (
    <div className="rounded-xl border border-space-600 bg-space-800 px-5 py-4">
      <p className="text-[10px] uppercase tracking-wider text-slate-500">
        {label}
      </p>
      <p className={`mt-1 font-mono text-3xl font-bold ${accentClass}`}>
        {value}
      </p>
    </div>
  );
}
