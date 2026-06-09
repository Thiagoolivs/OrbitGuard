// Hook que busca snapshots + histórico e faz polling periódico.
import { useCallback, useEffect, useState } from "react";
import { api } from "../api/client";
import type { HistoryRow, MonitoringSnapshot } from "../types";

const POLL_INTERVAL_MS = 60_000; // 1 minuto

export function useMonitoring() {
  const [snapshots, setSnapshots] = useState<MonitoringSnapshot[]>([]);
  const [history, setHistory] = useState<HistoryRow[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [lastUpdate, setLastUpdate] = useState<Date | null>(null);

  const refresh = useCallback(async () => {
    try {
      setError(null);
      const [snap, hist] = await Promise.all([api.snapshot(), api.history()]);
      setSnapshots(snap);
      setHistory(hist);
      setLastUpdate(new Date());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erro desconhecido");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refresh();
    const timer = setInterval(refresh, POLL_INTERVAL_MS);
    return () => clearInterval(timer);
  }, [refresh]);

  return { snapshots, history, loading, error, lastUpdate, refresh };
}
