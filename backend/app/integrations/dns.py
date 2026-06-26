"""DNS over HTTPS lookup (Cloudflare)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class DNSAdapter(BaseAdapter):
    name = "dns"
    supports = ["domain", "all"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if ioc_type != "domain":
            return []
        try:
            async with await self._http() as c:
                r = await c.get("https://cloudflare-dns.com/dns-query",
                                params={"name": query, "type": "A"},
                                headers={"accept": "application/dns-json"})
                if r.status_code != 200:
                    return []
                d = r.json()
                answers = [a.get("data") for a in d.get("Answer", [])]
                if not answers:
                    return []
                return [SearchHit(value=query, type="domain", source="dns",
                                  risk_score=2.0, tags=["dns-a"],
                                  meta={"answers": answers})]
        except Exception:
            return []
