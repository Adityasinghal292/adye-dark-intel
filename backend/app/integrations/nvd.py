"""NVD CVE adapter (keyless)."""
from datetime import datetime
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class NVDAdapter(BaseAdapter):
    name = "nvd"
    supports = ["cve", "all"]
    BASE = "https://services.nvd.nist.gov/rest/json/cves/2.0"

    async def lookup(self, cve_id: str):
        try:
            async with await self._http() as c:
                r = await c.get(self.BASE, params={"cveId": cve_id.upper()})
                if r.status_code != 200:
                    return None
                items = r.json().get("vulnerabilities", [])
                if not items:
                    return None
                return items[0]
        except Exception:
            return None

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "cve" and not query.upper().startswith("CVE-"):
            return []
        try:
            async with await self._http() as c:
                r = await c.get(self.BASE, params={"cveId": query.upper()})
                if r.status_code != 200:
                    return [self._mock(query, "cve", risk_score=50.0, tags=["unverified"])]
                items = r.json().get("vulnerabilities", [])
                hits: list[SearchHit] = []
                for v in items:
                    cve = v.get("cve", {})
                    metrics = cve.get("metrics", {}).get("cvssMetricV31") or []
                    score = metrics[0]["cvssData"]["baseScore"] if metrics else 0.0
                    desc = next((d["value"] for d in cve.get("descriptions", [])
                                 if d.get("lang") == "en"), "")
                    hits.append(SearchHit(value=cve.get("id", query), type="cve", source="nvd",
                                          risk_score=score * 10,
                                          tags=["cve"], meta={"description": desc[:300]}))
                return hits
        except Exception:
            return [self._mock(query, "cve")]
