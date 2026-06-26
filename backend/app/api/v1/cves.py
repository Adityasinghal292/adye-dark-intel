"""CVE routes (NVD/CISA-KEV)."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import CVERecord, User
from app.schemas.cve import CVEOut
from app.integrations.nvd import NVDAdapter
from app.integrations.cisa_kev import CISAKEVAdapter

router = APIRouter(prefix="/cves", tags=["cves"])


@router.get("", response_model=list[CVEOut])
async def list_cves(severity: str | None = None, kev: bool | None = None,
                    limit: int = 50, offset: int = 0,
                    db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    stmt = select(CVERecord).order_by(CVERecord.published_at.desc().nullslast()).limit(limit).offset(offset)
    if severity:
        stmt = stmt.where(CVERecord.severity == severity)
    if kev is not None:
        stmt = stmt.where(CVERecord.kev == kev)
    rows = (await db.execute(stmt)).scalars().all()
    return rows


@router.get("/{cve_id}", response_model=CVEOut)
async def get_cve(cve_id: str, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    row = (await db.execute(select(CVERecord).where(CVERecord.cve_id == cve_id.upper()))).scalar_one_or_none()
    if row:
        return row
    nvd = NVDAdapter()
    fresh = await nvd.lookup(cve_id)
    if not fresh:
        raise HTTPException(404, "CVE not found")
    return fresh


@router.post("/sync/kev", status_code=202)
async def sync_kev(user: User = Depends(get_current_user)):
    """Kick off CISA KEV sync."""
    from app.workers.tasks import sync_cisa_kev_task
    sync_cisa_kev_task.delay()
    return {"status": "queued"}
