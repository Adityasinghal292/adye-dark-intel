"""Autocomplete suggestions across IOCs, CVEs, actors, malware."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import IOC, CVERecord, ThreatActor, MalwareFamily, User

router = APIRouter(prefix="/search", tags=["search"])


@router.get("/autocomplete")
async def autocomplete(q: str = Query(min_length=2, max_length=64), limit: int = 8,
                       db: AsyncSession = Depends(get_db),
                       user: User = Depends(get_current_user)):
    like = f"{q.lower()}%"
    contains = f"%{q.lower()}%"
    out: list[dict] = []

    iocs = (await db.execute(
        select(IOC.value, IOC.type).where(func.lower(IOC.value).like(like)).limit(limit)
    )).all()
    out += [{"value": v, "type": t, "kind": "ioc"} for v, t in iocs]

    cves = (await db.execute(
        select(CVERecord.cve_id).where(func.lower(CVERecord.cve_id).like(like)).limit(limit)
    )).scalars().all()
    out += [{"value": v, "type": "cve", "kind": "cve"} for v in cves]

    actors = (await db.execute(
        select(ThreatActor.name).where(func.lower(ThreatActor.name).like(contains)).limit(limit)
    )).scalars().all()
    out += [{"value": v, "type": "actor", "kind": "actor"} for v in actors]

    mw = (await db.execute(
        select(MalwareFamily.name).where(func.lower(MalwareFamily.name).like(contains)).limit(limit)
    )).scalars().all()
    out += [{"value": v, "type": "malware", "kind": "malware"} for v in mw]

    return {"q": q, "suggestions": out[:limit * 2]}
