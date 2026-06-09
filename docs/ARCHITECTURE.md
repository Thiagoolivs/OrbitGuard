# Arquitetura — OrbitGuard AI

## 1. Visão geral

OrbitGuard AI é uma plataforma de monitoramento climático que transforma dados
de satélite/estações em **alertas inteligentes** para prevenção de eventos
climáticos (seca, queimadas, temperatura extrema).

```
┌──────────────┐   HTTP/JSON   ┌──────────────┐   SQLAlchemy   ┌──────────────┐
│  Frontend    │ ────────────▶ │   FastAPI    │ ─────────────▶ │  PostgreSQL  │
│ React + Vite │ ◀──────────── │   (backend)  │ ◀───────────── │              │
│  Leaflet     │               │              │                └──────────────┘
└──────────────┘               │   Serviços   │
                               │   de domínio │   HTTPS
                               │      │       │ ─────────────▶  Open-Meteo API
                               └──────┴───────┘                 (clima real)
```

## 2. Fluxo de dados

1. O frontend chama `GET /api/v1/monitoring/snapshot`.
2. Para cada região, o backend:
   - consulta o **Open-Meteo** (`weather_service`) → temperatura, umidade, vento;
   - avalia o **motor de risco** (`risk_engine`) → score (0-100) + nível;
   - gera **alertas** (`alert_service`);
   - **persiste** a leitura no PostgreSQL (histórico);
   - devolve um `MonitoringSnapshot`.
3. O frontend renderiza mapa, indicadores, alertas e tabela histórica.

## 3. Camadas (Clean Architecture simplificada)

| Camada            | Pasta                       | Responsabilidade                          |
| ----------------- | --------------------------- | ----------------------------------------- |
| Apresentação API  | `app/api/routes`            | HTTP, validação, status codes             |
| Casos de uso      | `app/services/monitoring_*` | Orquestração do domínio                    |
| Serviços domínio  | `app/services`              | Clima, risco, alertas (regras puras)      |
| Persistência      | `app/models`, `app/db`      | ORM, sessão, seed                         |
| Contratos (DTO)   | `app/schemas`               | Pydantic — entrada/saída                   |

A **regra de dependência** aponta sempre para dentro: as rotas dependem dos
serviços; os serviços não conhecem o FastAPI.

## 4. Motor de risco — substituível por ML

`risk_engine.py` define a interface `RiskEngine` com duas implementações:

- `RuleBasedRiskEngine` (MVP atual) — heurística determinística.
- `MLRiskEngine` — carrega `model.joblib` (scikit-learn); faz *fallback* para
  regras se o modelo não existir.

Trocar de regras para ML exige alterar **uma linha** (`_engine = MLRiskEngine()`),
sem impacto nas rotas. Treino: `python -m app.ml.train`.

## 5. Decisões de projeto

- **`create_all` + seed** em vez de Alembic: velocidade de MVP. Migrar para
  Alembic está no roadmap.
- **Polling de 60s** no frontend em vez de WebSocket: simplicidade.
- **Fallback de última leitura**: se o Open-Meteo cair, o dashboard continua
  exibindo o último estado conhecido.
- **CircleMarker** (Leaflet) colorido por risco em vez de ícones custom:
  comunica severidade instantaneamente.
