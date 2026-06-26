"""SecurityTrails passive DNS."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class SecurityTrailsAdapter(BaseAdapter):
    name = "securitytrails"
    supports = ["domain", "ip", "all"]
    requires_key = True

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type not in ("domain", "ip"):
            return []
        if not settings.SECURITYTRAILS_API_KEY:
            return [self._mock(query, ioc_type, risk_score=15.0,
                               tags=["mock", "securitytrails"])]
        try:
            async with await self._http() as c:
                r = await c.get(f"https://api.securitytrails.com/v1/domain/{query}",
                                headers={"APIKEY": settings.SECURITYTRAILS_API_KEY})
                if r.status_code != 200:
                    return []
                d = r.json()
                return [SearchHit(value=query, type=ioc_type, source="securitytrails",
                                  risk_score=10.0, tags=["passive-dns"],
                                  meta={"subdomain_count": d.get("subdomain_count")})]
        except Exception:
            return []
