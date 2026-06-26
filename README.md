# ADYE Dark Intel

OSINT cyber threat intelligence search platform for SOC, DFIR, CERT and security researchers.

> Scope: **public, lawful** threat intelligence sources only — CVE/NVD/KEV, MITRE ATT&CK,
> URLHaus, MalwareBazaar, OpenPhish, AbuseIPDB, AlienVault OTX, Shodan, HIBP, VirusTotal,
> SecurityTrails, RDAP WHOIS, Spamhaus DROP, DoH. No crawling of illegal marketplaces,
> stolen credential dumps, or criminal content.

## Quick start

```bash
git clone <this repo>
cd adye-dark-intel
cp backend/.env.example backend/.env
./scripts/deploy.sh
```

Then open:

- App: http://localhost/
- API docs: http://localhost/api/docs
- Default admin: `admin@adye.local` / `ChangeMe123!`

## Stack

| Layer        | Tech                                                       |
| ------------ | ---------------------------------------------------------- |
| Frontend     | Next.js 14, React 18, TypeScript, Tailwind, Framer Motion  |
| Backend      | FastAPI, SQLAlchemy 2 (async), Alembic, JWT, RBAC, API keys |
| Datastores   | Postgres 16, Redis 7, Elasticsearch 8                      |
| Workers      | Celery + Celery Beat                                       |
| Edge         | Nginx reverse proxy                                        |
| CI           | GitHub Actions (tests + build + compose validate)          |

## Layout

```
backend/        FastAPI app, integrations, workers, migrations, tests
frontend/       Next.js app with dark glassmorphism UI
infra/nginx/    Reverse proxy config
.github/        CI workflow
scripts/        deploy.sh, dev.sh, reset.sh
docs/           API.md, ARCHITECTURE.md
docker-compose.yml
```

## Integrations

All providers are implemented as adapters in `backend/app/integrations/`.
Adapters that require API keys (VirusTotal, Shodan, HIBP, AbuseIPDB, OTX,
SecurityTrails) **return mock data** until you set the corresponding key in
`backend/.env`. Keyless adapters (NVD, CISA KEV, URLHaus, MalwareBazaar,
OpenPhish, Spamhaus, RDAP WHOIS, Cloudflare DoH, MITRE ATT&CK) call real
endpoints out of the box.

## Tests

```bash
cd backend && pytest -q
cd frontend && npm run typecheck && npm run build
docker compose config
```

## Security & legality

This tool is intended exclusively for **defensive** intelligence work — incident
response, threat hunting, vulnerability prioritization, and security research.
Operators are responsible for complying with their jurisdiction's laws and the
terms of service of every upstream data provider.

## License

MIT
