# Roadmap — OrbitGuard AI

## ✅ Fase 0 — MVP (atual)

- Dashboard único (mapa + indicadores + alertas + histórico)
- Integração Open-Meteo (clima real)
- Motor de risco por regras
- Persistência PostgreSQL + histórico
- Docker Compose (db + backend + frontend)

## 🔜 Fase 1 — Robustez

- [ ] Migrações com **Alembic** (substituir `create_all`)
- [ ] Testes: `pytest` (backend) + `vitest`/RTL (frontend)
- [ ] Agendador (APScheduler/Celery) coletando leituras a cada N minutos,
      desacoplado do request do usuário
- [ ] Cache de respostas do Open-Meteo (Redis) para reduzir chamadas
- [ ] Variáveis de ambiente / secrets via `.env` + validação no boot

## 🤖 Fase 2 — Inteligência (Machine Learning)

- [ ] Coletar histórico real rotulado (eventos de seca/queimada — INPE, NASA FIRMS)
- [ ] Treinar classificador de risco (`MLRiskEngine`) com scikit-learn
- [ ] Feature engineering: tendência de temperatura, dias sem chuva, NDVI
- [ ] Avaliação (precisão/recall) e versionamento de modelo (MLflow)
- [ ] Previsão de risco para as próximas 24–72h (séries temporais)

## 🛰️ Fase 3 — Dados satelitais avançados

- [ ] Integração com imagens de satélite (Sentinel-2, Landsat via STAC)
- [ ] Camadas GIS no mapa (focos de calor NASA FIRMS, índices de vegetação)
- [ ] Recorte por bioma / bacia hidrográfica
- [ ] Heatmaps e séries temporais interativas

## 🚀 Fase 4 — Produto

- [ ] Autenticação e multiusuário (organizações/regiões customizadas)
- [ ] Notificações (e-mail/SMS/push) ao cruzar limiares
- [ ] Painel administrativo para cadastrar regiões dinamicamente
- [ ] Deploy gerenciado (Kubernetes) + observabilidade (Prometheus/Grafana)
- [ ] API pública documentada para terceiros
