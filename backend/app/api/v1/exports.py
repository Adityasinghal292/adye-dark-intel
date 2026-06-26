"""Export search results as CSV / JSON / PDF."""
import csv
import io
import json
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.api.deps import get_current_user
from app.models import User
from app.schemas.search import SearchRequest
from app.services.search_engine import run_search
from app.services.pdf_export import render_search_pdf
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/exports", tags=["exports"])


@router.post("/csv")
async def export_csv(payload: SearchRequest, db: AsyncSession = Depends(get_db),
                     user: User = Depends(get_current_user)):
    hits, _ = await run_search(db, payload)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["value", "type", "source", "risk_score", "tags"])
    for h in hits:
        writer.writerow([h.value, h.type, h.source, h.risk_score, ";".join(h.tags or [])])
    buf.seek(0)
    return StreamingResponse(iter([buf.getvalue()]), media_type="text/csv",
                             headers={"Content-Disposition": "attachment; filename=adye-export.csv"})


@router.post("/json")
async def export_json(payload: SearchRequest, db: AsyncSession = Depends(get_db),
                      user: User = Depends(get_current_user)):
    hits, total = await run_search(db, payload)
    body = json.dumps({"query": payload.query, "total": total,
                       "hits": [h.model_dump() for h in hits]}, indent=2)
    return StreamingResponse(iter([body]), media_type="application/json",
                             headers={"Content-Disposition": "attachment; filename=adye-export.json"})


@router.post("/pdf")
async def export_pdf(payload: SearchRequest, db: AsyncSession = Depends(get_db),
                     user: User = Depends(get_current_user)):
    hits, total = await run_search(db, payload)
    pdf_bytes = render_search_pdf(payload.query, total, [h.model_dump() for h in hits])
    return StreamingResponse(iter([pdf_bytes]), media_type="application/pdf",
                             headers={"Content-Disposition": "attachment; filename=adye-export.pdf"})
