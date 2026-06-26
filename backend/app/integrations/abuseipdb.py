"""AbuseIPDB adapter."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class AbuseIPDBAdapter(BaseAdapter):
    name = "abuseipdb"
    supports = ["ip", "all"]
    requires_key = True
    URL = "https://api.abuseipdb.com/api/v2/check"

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "ip":
            return []
        if not settings.ABUSEIPDB_API_KEY:
            return [self._mock(query, "ip", risk_score=40.0,
                               tags=["mock", "abuseipdb"])]
        try:
            async with await self._http() as c:
                r = await c.get(self.URL,
                                params={"ipAddress": query, "maxAgeInDays": 90},
                                headers={"Key": settings.ABUSEIPDB_API_KEY,
                                         "Accept": "application/json"})
                if r.status_code != 200:
                    return []
                d = r.json().get("data", {})
                return [SearchHit(value=query, type="ip", source="abuseipdb",
                                  risk_score=float(d.get("abuseConfidenceScore", 0)),
                                  tags=["reported"],
                                  meta={"country": d.get("countryCode"),
                                        "isp": d.get("isp"),
                                        "reports": d.get("totalReports")})]
        except Exception:
            return []
