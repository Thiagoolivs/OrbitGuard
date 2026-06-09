"""Motor de risco climático.

Estratégia de projeto (Clean Architecture): definimos uma interface
`RiskEngine` e duas implementações:

  * `RuleBasedRiskEngine`  — heurística simples (MVP atual).
  * `MLRiskEngine`         — placeholder que carrega um modelo scikit-learn
                              treinado (.joblib) e prevê o score.

A camada de API depende apenas da função `get_risk_engine()`, então a troca
de regras → ML não impacta o restante do sistema.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

logger = logging.getLogger(__name__)

# Níveis canônicos
RISK_LOW = "BAIXO"
RISK_MEDIUM = "MEDIO"
RISK_HIGH = "ALTO"

STATUS_LABELS = {
    RISK_LOW: "ESTÁVEL",
    RISK_MEDIUM: "ATENÇÃO",
    RISK_HIGH: "ALTO RISCO",
}


@dataclass(slots=True)
class RiskResult:
    score: float  # 0-100
    level: str
    status_label: str


class RiskEngine(Protocol):
    """Contrato de qualquer motor de risco."""

    def evaluate(
        self, temperature: float, humidity: float, wind_speed: float = 0.0
    ) -> RiskResult: ...


class RuleBasedRiskEngine:
    """Motor baseado em regras determinísticas.

    Regras do MVP:
      * temp > 35 °C e umidade < 40 %  -> ALTO
      * temp > 30 °C e umidade < 50 %  -> MÉDIO
      * caso contrário                 -> BAIXO

    O `score` (0-100) é uma combinação contínua de calor + secura + vento,
    útil para o gauge do dashboard e para servir de rótulo no futuro
    treinamento supervisionado.
    """

    def evaluate(
        self, temperature: float, humidity: float, wind_speed: float = 0.0
    ) -> RiskResult:
        # Componente de calor (0-1): satura a partir de ~45 °C
        heat = _clamp((temperature - 20.0) / 25.0)
        # Componente de secura (0-1): 100% umidade -> 0, 0% umidade -> 1
        dryness = _clamp((100.0 - humidity) / 100.0)
        # Componente de vento (0-1): satura a partir de 40 km/h (espalha fogo)
        wind = _clamp(wind_speed / 40.0)

        score = (0.5 * heat + 0.4 * dryness + 0.1 * wind) * 100.0

        if temperature > 35 and humidity < 40:
            level = RISK_HIGH
        elif temperature > 30 and humidity < 50:
            level = RISK_MEDIUM
        else:
            level = RISK_LOW

        return RiskResult(
            score=round(score, 1),
            level=level,
            status_label=STATUS_LABELS[level],
        )


class MLRiskEngine:
    """Motor baseado em modelo scikit-learn (evolução futura).

    Espera um arquivo `model.joblib` contendo um estimador com `.predict`.
    Se o modelo não existir, faz fallback transparente para regras — isso
    mantém o MVP sempre operacional.
    """

    def __init__(self, model_path: str | Path = "app/ml/model.joblib") -> None:
        self._fallback = RuleBasedRiskEngine()
        self._model = None
        path = Path(model_path)
        if path.exists():
            try:
                import joblib

                self._model = joblib.load(path)
                logger.info("Modelo ML de risco carregado: %s", path)
            except Exception as exc:  # noqa: BLE001 - fallback robusto
                logger.warning("Falha ao carregar modelo ML (%s). Usando regras.", exc)

    def evaluate(
        self, temperature: float, humidity: float, wind_speed: float = 0.0
    ) -> RiskResult:
        if self._model is None:
            return self._fallback.evaluate(temperature, humidity, wind_speed)

        import numpy as np

        features = np.array([[temperature, humidity, wind_speed]])
        score = float(self._model.predict(features)[0])
        score = max(0.0, min(100.0, score))

        if score >= 70:
            level = RISK_HIGH
        elif score >= 40:
            level = RISK_MEDIUM
        else:
            level = RISK_LOW

        return RiskResult(
            score=round(score, 1),
            level=level,
            status_label=STATUS_LABELS[level],
        )


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


# Estratégia ativa do MVP. Troque por MLRiskEngine() quando houver modelo.
_engine: RiskEngine = RuleBasedRiskEngine()


def get_risk_engine() -> RiskEngine:
    """Retorna o motor de risco ativo (injeção de dependência simples)."""
    return _engine
