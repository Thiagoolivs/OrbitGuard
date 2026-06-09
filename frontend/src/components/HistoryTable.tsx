import type { HistoryRow } from "../types";
import { riskBadgeClass, formatTime } from "../lib/risk";

interface HistoryTableProps {
  rows: HistoryRow[];
}

export function HistoryTable({ rows }: HistoryTableProps) {
  return (
    <div className="rounded-xl border border-space-600 bg-space-700/40 p-5">
      <h3 className="mb-3 text-sm font-semibold uppercase tracking-wider text-slate-300">
        Histórico de Leituras
      </h3>

      <div className="max-h-80 overflow-auto">
        <table className="w-full text-left text-sm">
          <thead className="sticky top-0 bg-space-800 text-[11px] uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-3 py-2 font-medium">Data</th>
              <th className="px-3 py-2 font-medium">Cidade</th>
              <th className="px-3 py-2 font-medium">Temp.</th>
              <th className="px-3 py-2 font-medium">Umid.</th>
              <th className="px-3 py-2 font-medium">Risco</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-space-600">
            {rows.length === 0 && (
              <tr>
                <td colSpan={5} className="px-3 py-6 text-center text-slate-500">
                  Sem leituras registradas ainda.
                </td>
              </tr>
            )}
            {rows.map((row) => (
              <tr key={row.id} className="hover:bg-space-700/40">
                <td className="px-3 py-2 font-mono text-xs text-slate-400">
                  {formatTime(row.recorded_at)}
                </td>
                <td className="px-3 py-2 text-slate-200">{row.region_name}</td>
                <td className="px-3 py-2 font-mono text-slate-300">
                  {row.temperature.toFixed(1)}°C
                </td>
                <td className="px-3 py-2 font-mono text-slate-300">
                  {row.humidity.toFixed(0)}%
                </td>
                <td className="px-3 py-2">
                  <span
                    className={`rounded-full border px-2 py-0.5 text-[11px] font-semibold ${riskBadgeClass[row.risk_level]}`}
                  >
                    {row.risk_level}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
