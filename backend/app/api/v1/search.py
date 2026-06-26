"""Universal search endpoint."""
import time
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import User
from app.schemas.search import SearchRequest, SearchResponse
from app.services.search_engine import run_search
from app.services.audit import log_action

router = APIRouter(prefix="/search", tags=["search"])


@router.post("", response_model=SearchResponse)
async def search(payload: SearchRequest, db: AsyncSession = Depends(get_db),
                 user: User = Depends(get_current_user)):
    started = time.time()
    hits, total = await run_search(db, payload)
    took = int((time.time() - started) * 1000)
    await log_action(db, user.id, "search.run", target=payload.query,
                     meta={"type": payload.type, "results": total, "took_ms": took})
    return SearchResponse(query=payload.query, total=total, took_ms=took, hits=hits)
