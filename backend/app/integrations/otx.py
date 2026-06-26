"""AlienVault OTX pulses."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class OTXAdapter(BaseAdapter):
    name = "alienvault-otx"
    supports = ["domain", "ip", "hash", "url", "all"]
    requires_key = True

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type not in ("domain", "ip", "hash", "url"):
            return []
        if not settings.OTX_API_KEY:
            return [self._mock(query, ioc_type, risk_score=35.0,
                               tags=["mock", "otx"])]
        endpoint = {
            "domain": f"https://otx.alienvault.com/api/v1/indicators/domain/{query}/general",
            "ip": f"https://otx.alienvault.com/api/v1/indicators/IPv4/{query}/general",
            "hash": f"https://otx.alienvault.com/api/v1/indicators/file/{query}/general",
            "url": f"https://otx.alienvault.com/api/v1/indicators/url/{query}/general",
        }[ioc_type]
        try:
            async with await self._http() as c:
                r = await c.get(endpoint, headers={"X-OTX-API-KEY": settings.OTX_API_KEY})
                if r.status_code != 200:
                    return []
                d = r.json()
                pulses = d.get("pulse_info", {}).get("count", 0)
                return [SearchHit(value=query, type=ioc_type, source="alienvault-otx",
                                  risk_score=min(100.0, pulses * 5.0),
                                  tags=["pulses"],
                                  meta={"pulse_count": pulses})]
        except Exception:
            return []
