"""Dashboard analytics + MITRE ATT&CK summary."""
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import IOC, CVERecord, SearchHistory, AuditLog, User

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/stats")
async def stats(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    total_iocs = (await db.execute(select(func.count(IOC.id)))).scalar() or 0
    total_cves = (await db.execute(select(func.count(CVERecord.id)))).scalar() or 0
    kev_count = (await db.execute(select(func.count(CVERecord.id)).where(CVERecord.kev == True))).scalar() or 0
    last_24 = datetime.now(timezone.utc) - timedelta(hours=24)
    searches_24h = (await db.execute(
        select(func.count(SearchHistory.id)).where(SearchHistory.created_at >= last_24)
    )).scalar() or 0
    audit_24h = (await db.execute(
        select(func.count(AuditLog.id)).where(AuditLog.created_at >= last_24)
    )).scalar() or 0
    return {
        "total_iocs": total_iocs,
        "total_cves": total_cves,
        "kev_cves": kev_count,
        "searches_24h": searches_24h,
        "events_24h": audit_24h,
    }


@router.get("/timeline")
async def timeline(days: int = 14, db: AsyncSession = Depends(get_db),
                   user: User = Depends(get_current_user)):
    """IOCs observed per day for the last N days."""
    since = datetime.now(timezone.utc) - timedelta(days=days)
    rows = (await db.execute(
        select(func.date(IOC.last_seen).label("d"), func.count(IOC.id).label("c"))
        .where(IOC.last_seen >= since)
        .group_by(func.date(IOC.last_seen))
        .order_by(func.date(IOC.last_seen))
    )).all()
    return [{"date": str(r.d), "count": int(r.c)} for r in rows]


@router.get("/mitre")
async def mitre_summary(user: User = Depends(get_current_user)):
    """Static MITRE ATT&CK tactic summary (would be enriched from real data)."""
    return {
        "tactics": [
            {"id": "TA0001", "name": "Initial Access", "count": 42},
            {"id": "TA0002", "name": "Execution", "count": 31},
            {"id": "TA0003", "name": "Persistence", "count": 18},
            {"id": "TA0004", "name": "Privilege Escalation", "count": 22},
            {"id": "TA0005", "name": "Defense Evasion", "count": 47},
            {"id": "TA0006", "name": "Credential Access", "count": 29},
            {"id": "TA0007", "name": "Discovery", "count": 25},
            {"id": "TA0008", "name": "Lateral Movement", "count": 14},
            {"id": "TA0009", "name": "Collection", "count": 11},
            {"id": "TA0010", "name": "Exfiltration", "count": 9},
            {"id": "TA0011", "name": "Command and Control", "count": 36},
            {"id": "TA0040", "name": "Impact", "count": 17},
        ]
    }
