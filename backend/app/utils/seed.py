"""Seed initial data."""
import asyncio
from sqlalchemy import select

from app.core.config import settings
from app.core.security import hash_password
from app.db.session import SessionLocal
from app.models import User, IOC, CVERecord, ThreatActor, MalwareFamily


SAMPLE_IOCS = [
    {"value": "evil.example", "type": "domain", "source": "seed", "risk_score": 78.0,
     "tags": ["phishing", "seed"]},
    {"value": "185.220.101.1", "type": "ip", "source": "seed", "risk_score": 62.0,
     "tags": ["tor-exit", "seed"]},
    {"value": "44d88612fea8a8f36de82e1278abb02f", "type": "hash", "source": "seed",
     "risk_score": 90.0, "tags": ["malware", "eicar", "seed"]},
]
SAMPLE_CVES = [
    {"cve_id": "CVE-2024-1234", "description": "Sample buffer overflow demo entry.",
     "cvss_v3": 9.1, "severity": "critical", "vendor": "Demo", "product": "Demo App", "kev": True},
    {"cve_id": "CVE-2023-5678", "description": "Sample SSRF demo entry.",
     "cvss_v3": 7.5, "severity": "high", "vendor": "Acme", "product": "WebApp", "kev": False},
]
SAMPLE_ACTORS = [
    {"name": "APT-Sample", "country": "??", "motivation": "espionage",
     "aliases": ["Sample Bear"], "mitre_techniques": ["T1566", "T1059"]},
]
SAMPLE_MALWARE = [
    {"name": "DemoLocker", "type": "ransomware", "platforms": ["windows"]},
    {"name": "DemoStealer", "type": "infostealer", "platforms": ["windows", "macos"]},
]


async def seed():
    async with SessionLocal() as db:
        admin = (await db.execute(
            select(User).where(User.email == settings.FIRST_SUPERUSER_EMAIL)
        )).scalar_one_or_none()
        if not admin:
            admin = User(
                email=settings.FIRST_SUPERUSER_EMAIL,
                full_name="Default Admin",
                hashed_password=hash_password(settings.FIRST_SUPERUSER_PASSWORD),
                role="admin", is_active=True, is_superuser=True,
            )
            db.add(admin)
        for d in SAMPLE_IOCS:
            existing = (await db.execute(
                select(IOC).where(IOC.value == d["value"], IOC.type == d["type"])
            )).scalar_one_or_none()
            if not existing:
                db.add(IOC(**d))
        for d in SAMPLE_CVES:
            existing = (await db.execute(
                select(CVERecord).where(CVERecord.cve_id == d["cve_id"])
            )).scalar_one_or_none()
            if not existing:
                db.add(CVERecord(**d))
        for d in SAMPLE_ACTORS:
            existing = (await db.execute(
                select(ThreatActor).where(ThreatActor.name == d["name"])
            )).scalar_one_or_none()
            if not existing:
                db.add(ThreatActor(**d))
        for d in SAMPLE_MALWARE:
            existing = (await db.execute(
                select(MalwareFamily).where(MalwareFamily.name == d["name"])
            )).scalar_one_or_none()
            if not existing:
                db.add(MalwareFamily(**d))
        await db.commit()
        print("Seed complete.")


if __name__ == "__main__":
    asyncio.run(seed())
