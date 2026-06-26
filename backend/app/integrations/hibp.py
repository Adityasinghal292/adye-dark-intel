"""Have I Been Pwned email breach lookup."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class HIBPAdapter(BaseAdapter):
    name = "hibp"
    supports = ["email", "all"]
    requires_key = True

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "email":
            return []
        if not settings.HIBP_API_KEY:
            return [self._mock(query, "email", risk_score=45.0,
                               tags=["mock", "breach-check"])]
        try:
            async with await self._http() as c:
                r = await c.get(
                    f"https://haveibeenpwned.com/api/v3/breachedaccount/{query}",
                    headers={"hibp-api-key": settings.HIBP_API_KEY, "user-agent": "ADYE"},
                    params={"truncateResponse": "false"})
                if r.status_code == 404:
                    return []
                if r.status_code != 200:
                    return []
                breaches = r.json()
                return [SearchHit(value=query, type="email", source="hibp",
                                  risk_score=min(100.0, len(breaches) * 10.0),
                                  tags=[b["Name"] for b in breaches[:5]],
                                  meta={"breach_count": len(breaches)})]
        except Exception:
            return []
