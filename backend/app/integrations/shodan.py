"""Shodan host lookup."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class ShodanAdapter(BaseAdapter):
    name = "shodan"
    supports = ["ip", "all"]
    requires_key = True

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "ip":
            return []
        if not settings.SHODAN_API_KEY:
            return [self._mock(query, "ip", risk_score=20.0, tags=["mock", "shodan"])]
        try:
            async with await self._http() as c:
                r = await c.get(f"https://api.shodan.io/shodan/host/{query}",
                                params={"key": settings.SHODAN_API_KEY})
                if r.status_code != 200:
                    return []
                d = r.json()
                return [SearchHit(value=query, type="ip", source="shodan",
                                  risk_score=float(len(d.get("ports", []))) * 5,
                                  tags=d.get("tags", []),
                                  meta={"org": d.get("org"), "country": d.get("country_name"),
                                        "ports": d.get("ports", [])[:30]})]
        except Exception:
            return []
