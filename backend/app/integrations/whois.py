"""WHOIS via RDAP (keyless)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class WhoisAdapter(BaseAdapter):
    name = "rdap-whois"
    supports = ["domain", "all"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "domain":
            return []
        try:
            async with await self._http() as c:
                r = await c.get(f"https://rdap.org/domain/{query}")
                if r.status_code != 200:
                    return []
                d = r.json()
                return [SearchHit(value=query, type="domain", source="rdap-whois",
                                  risk_score=5.0, tags=["whois"],
                                  meta={"handle": d.get("handle"),
                                        "events": d.get("events", [])[:3]})]
        except Exception:
            return []
