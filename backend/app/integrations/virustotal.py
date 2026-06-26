"""VirusTotal v3."""
from app.core.config import settings
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit


class VirusTotalAdapter(BaseAdapter):
    name = "virustotal"
    supports = ["hash", "domain", "ip", "url", "all"]
    requires_key = True

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        if not settings.VIRUSTOTAL_API_KEY:
            return [self._mock(query, ioc_type, risk_score=30.0,
                               tags=["mock", "virustotal"])]
        endpoint = {
            "hash": f"https://www.virustotal.com/api/v3/files/{query}",
            "domain": f"https://www.virustotal.com/api/v3/domains/{query}",
            "ip": f"https://www.virustotal.com/api/v3/ip_addresses/{query}",
        }.get(ioc_type)
        if not endpoint:
            return []
        try:
            async with await self._http() as c:
                r = await c.get(endpoint, headers={"x-apikey": settings.VIRUSTOTAL_API_KEY})
                if r.status_code != 200:
                    return []
                attrs = r.json().get("data", {}).get("attributes", {})
                stats = attrs.get("last_analysis_stats", {})
                malicious = stats.get("malicious", 0)
                total = sum(stats.values()) or 1
                return [SearchHit(value=query, type=ioc_type, source="virustotal",
                                  risk_score=min(100.0, malicious / total * 100),
                                  tags=["scanned"],
                                  meta={"malicious": malicious, "total_engines": total})]
        except Exception:
            return []
