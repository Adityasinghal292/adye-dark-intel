"""BGPView - ASN / organization lookup (keyless)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class BGPViewAdapter(BaseAdapter):
    name = "bgpview"
    supports = ["asn", "ip", "org", "all"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        q = query.strip().upper()
        url = None
        if q.startswith("AS"):
            url = f"https://api.bgpview.io/asn/{q[2:]}"
        elif ioc_type == "ip":
            url = f"https://api.bgpview.io/ip/{query}"
        elif ioc_type == "org":
            url = f"https://api.bgpview.io/search?query_term={query}"
        if not url:
            return []
        try:
            async with await self._http() as c:
                r = await c.get(url)
                if r.status_code != 200:
                    return []
                d = r.json().get("data", {})
                if isinstance(d, dict):
                    name = d.get("name") or d.get("description_short") or query
                    return [SearchHit(value=str(name), type=ioc_type or "asn", source="bgpview",
                                      risk_score=10.0, tags=["asn"],
                                      meta={"country": d.get("country_code"),
                                            "ix_count": len(d.get("ix", []))[:1] if isinstance(d.get("ix"), list) else None})]
        except Exception:
            return []
        return []
