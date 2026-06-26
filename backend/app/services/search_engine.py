"""Search aggregator: queries internal DB + integration adapters."""
import asyncio
from typing import Tuple

from sqlalchemy import select, or_, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import IOC, CVERecord, SearchHistory
from app.schemas.search import SearchHit, SearchRequest
from app.services.ioc_detect import detect_ioc_type
from app.integrations import REGISTRY


async def _from_db(db: AsyncSession, payload: SearchRequest) -> list[SearchHit]:
    q = f"%{payload.query.lower()}%"
    stmt = select(IOC).where(func.lower(IOC.value).like(q)).limit(payload.limit)
    if payload.type and payload.type not in ("all",):
        stmt = stmt.where(IOC.type == payload.type)
    rows = (await db.execute(stmt)).scalars().all()
    out = [SearchHit(value=r.value, type=r.type, source=r.source,
                     risk_score=r.risk_score, tags=r.tags or [], meta=r.meta or {}) for r in rows]

    if payload.type in ("all", "cve"):
        cves = (await db.execute(
            select(CVERecord).where(
                or_(func.lower(CVERecord.cve_id).like(q),
                    func.lower(CVERecord.description).like(q))
            ).limit(payload.limit)
        )).scalars().all()
        out.extend([SearchHit(value=c.cve_id, type="cve", source="nvd",
                              risk_score=(c.cvss_v3 or 0.0) * 10,
                              tags=(["kev"] if c.kev else []),
                              meta={"severity": c.severity, "vendor": c.vendor,
                                    "product": c.product}) for c in cves])
    return out


async def _from_integrations(payload: SearchRequest) -> list[SearchHit]:
    detected = detect_ioc_type(payload.query) if payload.type == "all" else payload.type
    tasks = []
    for adapter in REGISTRY:
        if detected in adapter.supports or "all" in adapter.supports:
            tasks.append(adapter.search(payload.query, detected))
    if not tasks:
        return []
    results = await asyncio.gather(*tasks, return_exceptions=True)
    hits: list[SearchHit] = []
    for res in results:
        if isinstance(res, Exception):
            continue
        hits.extend(res)
    return hits


async def run_search(db: AsyncSession, payload: SearchRequest) -> Tuple[list[SearchHit], int]:
    db_hits, ext_hits = await asyncio.gather(_from_db(db, payload), _from_integrations(payload))
    merged = db_hits + ext_hits
    # de-dupe by (value, type, source)
    seen: set[tuple[str, str, str]] = set()
    unique: list[SearchHit] = []
    for h in merged:
        key = (h.value.lower(), h.type, h.source)
        if key in seen:
            continue
        seen.add(key)
        unique.append(h)
    unique.sort(key=lambda h: h.risk_score, reverse=True)
    db.add(SearchHistory(query=payload.query, results_count=len(unique), duration_ms=0))
    await db.commit()
    return unique[payload.offset:payload.offset + payload.limit], len(unique)
