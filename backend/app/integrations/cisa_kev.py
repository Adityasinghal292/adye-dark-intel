"""CISA Known Exploited Vulnerabilities (keyless)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class CISAKEVAdapter(BaseAdapter):
    name = "cisa-kev"
    supports = ["cve", "all"]
    URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

    async def fetch_all(self) -> list[dict]:
        try:
            async with await self._http() as c:
                r = await c.get(self.URL)
                if r.status_code == 200:
                    return r.json().get("vulnerabilities", [])
        except Exception:
            pass
        return []

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if not query.upper().startswith("CVE-"):
            return []
        items = await self.fetch_all()
        q = query.upper()
        matched = [v for v in items if v.get("cveID") == q]
        return [SearchHit(value=v["cveID"], type="cve", source="cisa-kev",
                          risk_score=95.0, tags=["kev", "actively-exploited"],
                          meta={"vendor": v.get("vendorProject"),
                                "product": v.get("product"),
                                "date_added": v.get("dateAdded")})
                for v in matched]
