# API

Interactive docs live at `/api/docs` (Swagger) and `/api/redoc` once the backend is up.

## Auth

- `POST /api/v1/auth/register` — create reader account
- `POST /api/v1/auth/login` — returns JWT
- `GET /api/v1/auth/me`

Authorization header: `Bearer <jwt>` OR `X-API-Key: adye_xxx`.

## Search

- `POST /api/v1/search` — body `{ "query": "8.8.8.8", "type": "ip" }`
  - `type` ∈ `all|domain|ip|hash|email|url|cve|actor|malware`

## IOCs / CVEs / Cases

- `GET /api/v1/iocs` · `POST /api/v1/iocs` (analyst+)
- `GET /api/v1/cves` · `GET /api/v1/cves/{cve_id}` (live NVD fallback)
- `POST /api/v1/cves/sync/kev` — queue CISA KEV refresh
- `GET /api/v1/cases` · `POST /api/v1/cases` · `POST /api/v1/cases/{id}/notes`

## Dashboard

- `GET /api/v1/dashboard/stats`
- `GET /api/v1/dashboard/timeline?days=14`
- `GET /api/v1/dashboard/mitre`

## Exports

- `POST /api/v1/exports/csv|json|pdf`

## Admin (admin role)

- `GET /api/v1/admin/users`
- `GET /api/v1/admin/audit`
