"""PhishTank adapter (mock without key)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class PhishTankAdapter(BaseAdapter):
    name = "phishtank"
    supports = ["url", "all"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "url":
            return []
        return [self._mock(query, "url", risk_score=20.0, tags=["mock", "phishtank"])]
