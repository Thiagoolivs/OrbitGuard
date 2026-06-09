// Helpers de apresentação para níveis de risco.
import type { RiskLevel } from "../types";

export const riskColor: Record<RiskLevel, string> = {
  BAIXO: "#22c55e",
  MEDIO: "#f59e0b",
  ALTO: "#ef4444",
};

export const riskTextClass: Record<RiskLevel, string> = {
  BAIXO: "text-risk-low",
  MEDIO: "text-risk-medium",
  ALTO: "text-risk-high",
};

export const riskBadgeClass: Record<RiskLevel, string> = {
  BAIXO: "bg-risk-low/15 text-risk-low border-risk-low/40",
  MEDIO: "bg-risk-medium/15 text-risk-medium border-risk-medium/40",
  ALTO: "bg-risk-high/15 text-risk-high border-risk-high/40",
};

export function formatTime(iso: string): string {
  return new Date(iso).toLocaleString("pt-BR", {
    day: "2-digit",
    month: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  });
}
