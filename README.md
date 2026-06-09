# 🛰️ OrbitGuard AI

> Plataforma web de **monitoramento climático** baseada em dados satelitais e
> inteligência artificial. Transforma dados espaciais em **alertas inteligentes**
> para prevenção de eventos climáticos (seca, queimadas, temperatura extrema).

MVP acadêmico — visual de **centro de operações de missão espacial** (tema escuro).

![status](https://img.shields.io/badge/status-MVP-22d3ee) ![stack](https://img.shields.io/badge/stack-React%20%7C%20FastAPI%20%7C%20PostgreSQL-3b82f6)

---

## ✨ Funcionalidades

- 🗺️ **Mapa interativo** (Leaflet) do Brasil com regiões monitoradas, coloridas por risco
- 📊 **Painel de indicadores**: temperatura, umidade, vento, índice de risco e status
- 🌦️ **Dados climáticos reais** via [Open-Meteo](https://open-meteo.com/)
- ⚙️ **Motor de risco** por regras — estruturado para evoluir para **Machine Learning**
- ⚠️ **Alertas visuais** (seca, queimadas, temperatura extrema)
- 🗃️ **Histórico** persistido em PostgreSQL

## 🧱 Stack

| Camada    | Tecnologias                                              |
| --------- | ------------------------------------------------------- |
| Frontend  | React, Vite, TypeScript, TailwindCSS, Leaflet           |
| Backend   | Python, FastAPI, SQLAlchemy 2.0, Pydantic, httpx        |
| Banco     | PostgreSQL 16                                            |
| IA        | scikit-learn (estrutura para evolução)                  |
| Deploy    | Docker + Docker Compose                                 |

## 📁 Estrutura

```
OrbitGuard/
├── backend/
│   ├── app/
│   │   ├── api/          # rotas FastAPI (regions, monitoring, readings)
│   │   ├── core/         # config (pydantic-settings)
│   │   ├── db/           # engine, sessão, seed
│   │   ├── models/       # ORM (Region, Reading)
│   │   ├── schemas/      # DTOs Pydantic
│   │   ├── services/     # clima, risco, alertas, caso de uso
│   │   ├── ml/           # treino do modelo (evolução futura)
│   │   └── main.py       # entrypoint FastAPI
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/          # cliente HTTP tipado
│   │   ├── components/   # Header, MapPanel, IndicatorPanel, AlertsPanel, HistoryTable, RiskGauge
│   │   ├── hooks/        # useMonitoring (polling)
│   │   ├── lib/          # helpers de risco
│   │   ├── types/        # tipos compartilhados
│   │   └── App.tsx       # Dashboard
│   ├── Dockerfile
│   └── package.json
├── docs/                 # ARCHITECTURE.md, API.md, ROADMAP.md
└── docker-compose.yml
```

---

## 🚀 Como executar

### Opção A — Docker (recomendado, tudo de uma vez)

Pré-requisitos: **Docker** e **Docker Compose**.

```bash
docker compose up --build
```

Acesse:

- **Dashboard**: http://localhost:5173
- **API (Swagger)**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432 (orbitguard / orbitguard)

Para parar: `docker compose down` (use `-v` para apagar o volume do banco).

### Opção B — Desenvolvimento local (sem Docker)

**1. Banco** — suba um PostgreSQL (ou use o do compose: `docker compose up db`).

**2. Backend**

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows (PowerShell)
# source .venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
copy .env.example .env          # ajuste DATABASE_URL para localhost se necessário
uvicorn app.main:app --reload
```

> Ao subir, o backend cria as tabelas e popula as 4 regiões (São Paulo, Manaus,
> Porto Alegre, Recife) automaticamente.

**3. Frontend**

```bash
cd frontend
npm install
copy .env.example .env          # VITE_API_URL=http://localhost:8000
npm run dev
```

Acesse http://localhost:5173.

---

## 🤖 Evoluir o motor de risco para ML

```bash
cd backend
python -m app.ml.train          # gera app/ml/model.joblib
```

Depois, em `app/services/risk_engine.py`, troque:

```python
_engine: RiskEngine = RuleBasedRiskEngine()
# por:
_engine: RiskEngine = MLRiskEngine()
```

O `MLRiskEngine` faz *fallback* automático para regras se o modelo não existir.

---

## 📚 Documentação

- [Arquitetura](docs/ARCHITECTURE.md)
- [Referência da API](docs/API.md)
- [Roadmap](docs/ROADMAP.md)

## 🧪 Lógica de risco (MVP)

| Condição                              | Nível  |
| ------------------------------------- | ------ |
| temp > 35 °C **e** umidade < 40 %     | ALTO   |
| temp > 30 °C **e** umidade < 50 %     | MÉDIO  |
| caso contrário                        | BAIXO  |

O `risk_score` (0-100) combina calor + secura + vento, alimentando o medidor
circular do dashboard.
