"""IOC catalog routes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_role
from app.core.rbac import Role
from app.db.session import get_db
from app.models import IOC, User
from app.schemas.ioc import IOCCreate, IOCOut

router = APIRouter(prefix="/iocs", tags=["iocs"])


@router.get("", response_model=list[IOCOut])
async def list_iocs(type: str | None = None, limit: int = 50, offset: int = 0,
                    db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    stmt = select(IOC).order_by(IOC.last_seen.desc()).limit(limit).offset(offset)
    if type:
        stmt = stmt.where(IOC.type == type)
    rows = (await db.execute(stmt)).scalars().all()
    return rows


@router.post("", response_model=IOCOut, status_code=201)
async def create_ioc(payload: IOCCreate, db: AsyncSession = Depends(get_db),
                     user: User = Depends(require_role(Role.ANALYST))):
    row = IOC(**payload.model_dump())
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


@router.get("/{ioc_id}", response_model=IOCOut)
async def get_ioc(ioc_id: int, db: AsyncSession = Depends(get_db),
                  user: User = Depends(get_current_user)):
    row = (await db.execute(select(IOC).where(IOC.id == ioc_id))).scalar_one_or_none()
    if not row:
        raise HTTPException(404, "Not found")
    return row
