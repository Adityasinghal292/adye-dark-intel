# Deploy ADYE Dark Intel

Frontend on **Vercel**, backend on **Render** (free tiers). End state: public HTTPS URL.

## 0. Push to GitHub

```bash
cd adye-dark-intel
git init && git add -A && git commit -m "initial"
gh repo create adye-dark-intel --public --source=. --push
```

## 1. Deploy backend (Render)

1. Go to https://dashboard.render.com → **New +** → **Blueprint**.
2. Connect your GitHub account and pick the `adye-dark-intel` repo.
3. Render reads `backend/render.yaml` and provisions: web service, Celery worker, Postgres, Redis.
4. Wait ~5 min. You'll get a URL like `https://adye-backend.onrender.com`.
5. Sanity check: `curl https://adye-backend.onrender.com/health` → `{"status":"ok"}`.
6. Note the auto-generated `FIRST_SUPERUSER_PASSWORD` from the service's Environment tab — that's your admin login.

## 2. Deploy frontend (Vercel)

1. Go to https://vercel.com/new → import the same GitHub repo.
2. **Root Directory**: `frontend`
3. **Framework Preset**: Next.js (auto-detected).
4. Add env var:
   - `NEXT_PUBLIC_API_BASE` = `https://adye-backend.onrender.com`
5. Deploy. You'll get `https://adye-dark-intel.vercel.app`.

## 3. Wire CORS

Back on Render → `adye-backend` → Environment → update:
- `CORS_ORIGINS` = `["https://adye-dark-intel.vercel.app"]`

Click **Save, rebuild**. Open the Vercel URL → log in with `admin@adye.local` + the generated password. Done.

## Notes
- Render's free Postgres expires after 90 days — upgrade or rotate.
- Render free web services sleep after 15 min idle (first request after sleep is slow).
- Elasticsearch is **disabled** on Render free tier (ES needs >1 GB RAM). Search falls back to Postgres LIKE queries — fine for dev/demo. For production, add a managed ES (Bonsai, Elastic Cloud).
- For API-key integrations (VirusTotal/Shodan/HIBP/etc.), add them as env vars on the Render web service.
