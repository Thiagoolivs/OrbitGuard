"""Treino do modelo de risco climático (evolução futura — scikit-learn).

Este script é um PONTO DE PARTIDA. No MVP, o motor de risco usa regras
(`RuleBasedRiskEngine`). Aqui geramos dados sintéticos rotulados pela própria
regra para treinar um regressor que reproduz e suaviza o score — depois,
basta apontar `MLRiskEngine` para o `model.joblib` gerado.

Uso:
    python -m app.ml.train

Saída:
    app/ml/model.joblib
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor

from app.services.risk_engine import RuleBasedRiskEngine

MODEL_PATH = Path(__file__).parent / "model.joblib"


def generate_dataset(n: int = 5000, seed: int = 42):
    """Gera (X, y) sintéticos: features climáticas -> score de risco (regra)."""
    rng = np.random.default_rng(seed)
    temperature = rng.uniform(5, 48, n)
    humidity = rng.uniform(10, 100, n)
    wind = rng.uniform(0, 60, n)

    engine = RuleBasedRiskEngine()
    y = np.array(
        [engine.evaluate(t, h, w).score for t, h, w in zip(temperature, humidity, wind)]
    )
    X = np.column_stack([temperature, humidity, wind])
    return X, y


def main() -> None:
    import joblib

    X, y = generate_dataset()
    model = GradientBoostingRegressor(random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    print(f"Modelo salvo em {MODEL_PATH} (R²={model.score(X, y):.3f})")


if __name__ == "__main__":
    main()
