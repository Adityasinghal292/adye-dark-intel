"""Audit log helper."""
from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import AuditLog


async def log_action(db: AsyncSession, user_id: int | None, action: str,
                     target: str | None = None, meta: dict[str, Any] | None = None):
    db.add(AuditLog(user_id=user_id, action=action, target=target, meta=meta))
    await db.commit()
