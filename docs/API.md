# API — OrbitGuard AI

Base URL: `http://localhost:8000`
Prefixo: `/api/v1`
Docs interativas (Swagger): `http://localhost:8000/docs`

## Health

```
GET /health
→ { "status": "ok", "service": "OrbitGuard AI" }
```

## Regiões

```
GET /api/v1/regions
→ [ { "id": 1, "name": "São Paulo", "state": "SP", "latitude": -23.55, "longitude": -46.63 }, ... ]
```

## Monitoramento

Executa um ciclo (clima → risco → alertas → persiste) e retorna o snapshot.

```
GET /api/v1/monitoring/snapshot
→ [
    {
      "region_id": 1,
      "region_name": "São Paulo",
      "state": "SP",
      "latitude": -23.55,
      "longitude": -46.63,
      "temperature": 32.1,
      "humidity": 48,
      "wind_speed": 12,
      "risk_score": 64.2,
      "risk_level": "MEDIO",
      "status_label": "ATENÇÃO",
      "alerts": [ { "severity": "info", "icon": "🛰️", "message": "Condições sob observação" } ],
      "recorded_at": "2026-06-09T12:00:00Z"
    }
  ]

GET /api/v1/monitoring/snapshot/{region_id}
→ MonitoringSnapshot  (404 se região inexistente, 503 se clima indisponível)
```

## Histórico

```
GET /api/v1/readings/history?limit=50&region_id=1
→ [
    {
      "id": 10,
      "region_name": "Recife",
      "temperature": 30.5,
      "humidity": 60,
      "risk_level": "BAIXO",
      "risk_score": 38.0,
      "recorded_at": "2026-06-09T11:00:00Z"
    }
  ]
```
