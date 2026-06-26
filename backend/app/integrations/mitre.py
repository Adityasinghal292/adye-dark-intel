"""MITRE ATT&CK lookup (static fallback)."""
from app.integrations.base import BaseAdapter
from app.schemas.search import SearchHit

_TECH = {
    "T1566": ("Phishing", ["initial-access"]),
    "T1059": ("Command and Scripting Interpreter", ["execution"]),
    "T1486": ("Data Encrypted for Impact", ["impact", "ransomware"]),
    "T1078": ("Valid Accounts", ["initial-access", "persistence"]),
}


class MitreAdapter(BaseAdapter):
    name = "mitre-attack"
    supports = ["all", "actor", "malware"]

    async def search(self, query: str, ioc_type: str) -> list[SearchHit]:
        q = query.upper()
        if q in _TECH:
            name, tags = _TECH[q]
            return [SearchHit(value=q, type="technique", source="mitre-attack",
                              risk_score=60.0, tags=tags, meta={"name": name})]
        return []
