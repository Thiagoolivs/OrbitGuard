// Tipos compartilhados — espelham os schemas Pydantic do backend.

export type RiskLevel = "BAIXO" | "MEDIO" | "ALTO";

export interface Region {
  id: number;
  name: string;
  state: string;
  latitude: number;
  longitude: number;
}

export interface Alert {
  severity: "info" | "warning" | "critical";
  icon: string;
  message: string;
}

export interface MonitoringSnapshot {
  region_id: number;
  region_name: string;
  state: string;
  latitude: number;
  longitude: number;
  temperature: number;
  humidity: number;
  wind_speed: number | null;
  risk_score: number;
  risk_level: RiskLevel;
  status_label: string;
  alerts: Alert[];
  recorded_at: string;
}

export interface HistoryRow {
  id: number;
  region_name: string;
  temperature: number;
  humidity: number;
  risk_level: RiskLevel;
  risk_score: number;
  recorded_at: string;
}
