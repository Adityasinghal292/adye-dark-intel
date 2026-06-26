"""Background ingest tasks."""
import asyncio
from loguru import logger

from app.workers.celery_app import celery_app
from app.db.session import SessionLocal
from app.models import CVERecord, IOC
from app.integrations.cisa_kev import CISAKEVAdapter
from app.integrations.urlhaus import URLHausAdapter


async def _sync_kev():
    adapter = CISAKEVAdapter()
    items = await adapter.fetch_all()
    if not items:
        return 0
    async with SessionLocal() as db:
        for v in items:
            row = CVERecord(
                cve_id=v.get("cveID"),
                description=v.get("shortDescription", "")[:4000],
                severity="critical", kev=True,
                vendor=v.get("vendorProject"),
                product=v.get("product"),
            )
            await db.merge(row)
        await db.commit()
    return len(items)


@celery_app.task(name="app.workers.tasks.sync_cisa_kev_task")
def sync_cisa_kev_task() -> int:
    count = asyncio.run(_sync_kev())
    logger.info(f"CISA KEV sync: {count} entries")
    return count


@celery_app.task(name="app.workers.tasks.sync_urlhaus_task")
def sync_urlhaus_task() -> int:
    logger.info("URLHaus periodic refresh (stub)")
    return 0
