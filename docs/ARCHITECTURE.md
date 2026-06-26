# Architecture

```
                       ┌──────────────┐
                       │   Nginx :80  │
                       └─────┬────────┘
              ┌──────────────┴──────────────┐
              │                             │
        ┌──────────┐                  ┌───────────┐
        │ Frontend │ (Next.js)        │  Backend  │ (FastAPI)
        │  :3000   │ ───── REST ────► │   :8000   │
        └──────────┘                  └─────┬─────┘
                                            │
              ┌─────────────────────────────┼─────────────────────────────┐
              │                             │                             │
        ┌───────────┐                ┌─────────────┐               ┌────────────┐
        │ Postgres  │                │    Redis    │               │ Elastic    │
        │           │                │ celery/cache│               │ search     │
        └───────────┘                └──────┬──────┘               └────────────┘
                                            │
                                ┌───────────┴───────────┐
                                │                       │
                          ┌────────┐              ┌──────────┐
                          │ worker │              │   beat   │
                          │(celery)│              │(schedule)│
                          └────────┘              └──────────┘
```

Adapters live under `backend/app/integrations/*` and share `BaseAdapter`. The
search aggregator (`app/services/search_engine.py`) fans out to every adapter
whose `supports` list intersects the detected IOC type, then merges + dedupes +
ranks results by `risk_score`.
