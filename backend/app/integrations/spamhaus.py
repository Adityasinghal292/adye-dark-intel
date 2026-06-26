"""Spamhaus DROP/EDROP feed (keyless)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit

_FEED_URL = "https://www.spamhaus.org/drop/drop.txt"


class SpamhausAdapter(BaseAdapter):
    name = "spamhaus"
    supports = ["ip", "all"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "ip":
            return []
        try:
            async with await self._http() as c:
                r = await c.get(_FEED_URL)
                if r.status_code != 200:
                    return []
                # naive prefix check
                first_octet = query.split(".", 1)[0] + "."
                if first_octet in r.text:
                    return [SearchHit(value=query, type="ip", source="spamhaus",
                                      risk_score=55.0, tags=["drop-list"], meta={})]
        except Exception:
            pass
        return []
