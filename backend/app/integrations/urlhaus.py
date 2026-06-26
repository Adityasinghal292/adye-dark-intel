"""URLHaus (abuse.ch) - keyless POST API."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class URLHausAdapter(BaseAdapter):
    name = "urlhaus"
    supports = ["url", "domain", "all"]
    URL = "https://urlhaus-api.abuse.ch/v1/url/"

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type not in ("url", "domain", "all"):
            return []
        try:
            async with await self._http() as c:
                r = await c.post(self.URL, data={"url": query})
                if r.status_code != 200:
                    return []
                data = r.json()
                if data.get("query_status") == "ok":
                    return [SearchHit(value=query, type=ioc_type, source="urlhaus",
                                      risk_score=80.0,
                                      tags=data.get("tags") or ["malware-url"],
                                      meta={"threat": data.get("threat"),
                                            "date_added": data.get("date_added")})]
        except Exception:
            pass
        return []
