import type { RiskLevel } from "../types";
import { riskColor } from "../lib/risk";

interface RiskGaugeProps {
  score: number; // 0-100
  level: RiskLevel;
  size?: number;
}

/** Medidor circular (donut SVG) para o índice de risco. */
export function RiskGauge({ score, level, size = 140 }: RiskGaugeProps) {
  const stroke = 12;
  const radius = (size - stroke) / 2;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference * (1 - Math.min(score, 100) / 100);
  const color = riskColor[level];

  return (
    <div className="relative" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90">
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke="#1a2540"
          strokeWidth={stroke}
        />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke={color}
          strokeWidth={stroke}
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          style={{ transition: "stroke-dashoffset 0.6s ease" }}
        />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="font-mono text-3xl font-bold" style={{ color }}>
          {Math.round(score)}%
        </span>
        <span className="text-[10px] uppercase tracking-wider text-slate-400">
          Índice de Risco
        </span>
      </div>
    </div>
  );
}
