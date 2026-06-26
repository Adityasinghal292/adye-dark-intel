"""Base adapter interface."""
from typing import Any
import httpx
from app.schemas.search import SearchHit


class BaseAdapter:
    name: str = "base"
    supports: list[str] = []
    requires_key: bool = False
    api_key_env: str | None = None

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        raise NotImplementedError

    async def _http(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(timeout=10, follow_redirects=True,
                                 headers={"User-Agent": "ADYE-DarkIntel/0.1"})

    def _mock(self, query: str, ioc_type: str, **extra: Any) -> SearchHit:
        return SearchHit(value=query, type=ioc_type, source=self.name,
                         risk_score=extra.get("risk_score", 25.0),
                         tags=extra.get("tags", ["mock"]),
                         meta={"mock": True, **extra})
