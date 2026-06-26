"""OpenPhish feed (text feed, no key)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class OpenPhishAdapter(BaseAdapter):
    name = "openphish"
    supports = ["url", "domain", "all"]
    URL = "https://openphish.com/feed.txt"

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type not in ("url", "domain", "all"):
            return []
        try:
            async with await self._http() as c:
                r = await c.get(self.URL)
                if r.status_code != 200:
                    return []
                if query.lower() in r.text.lower():
                    return [SearchHit(value=query, type=ioc_type, source="openphish",
                                      risk_score=90.0, tags=["phishing"], meta={})]
        except Exception:
            pass
        return []
