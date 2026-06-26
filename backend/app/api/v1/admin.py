"""Admin-only routes."""
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_role
from app.core.rbac import Role
from app.db.session import get_db
from app.models import User, AuditLog
from app.schemas.user import UserOut

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users", response_model=list[UserOut])
async def list_users(db: AsyncSession = Depends(get_db),
                     _: User = Depends(require_role(Role.ADMIN))):
    return (await db.execute(select(User).order_by(User.created_at.desc()))).scalars().all()


@router.get("/audit")
async def list_audit(limit: int = 200, db: AsyncSession = Depends(get_db),
                     _: User = Depends(require_role(Role.ADMIN))):
    rows = (await db.execute(
        select(AuditLog).order_by(AuditLog.created_at.desc()).limit(limit)
    )).scalars().all()
    return [{"id": r.id, "user_id": r.user_id, "action": r.action, "target": r.target,
             "meta": r.meta, "created_at": r.created_at.isoformat()} for r in rows]
