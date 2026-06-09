// Cliente HTTP tipado para a API do OrbitGuard.
import type { HistoryRow, MonitoringSnapshot, Region } from "../types";

const BASE_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";
const API = `${BASE_URL}/api/v1`;

async function request<T>(path: string): Promise<T> {
  const res = await fetch(`${API}${path}`);
  if (!res.ok) {
    throw new Error(`Erro ${res.status} ao acessar ${path}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  regions: () => request<Region[]>("/regions"),
  snapshot: () => request<MonitoringSnapshot[]>("/monitoring/snapshot"),
  history: (limit = 50) =>
    request<HistoryRow[]>(`/readings/history?limit=${limit}`),
};
