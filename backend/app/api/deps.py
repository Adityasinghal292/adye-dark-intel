"""FastAPI dependencies: auth, RBAC, DB."""
from typing import AsyncGenerator

from fastapi import Depends, Header, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_token, verify_api_key
from app.core.rbac import Role, role_satisfies
from app.db.session import get_db
from app.models import User, ApiKey


async def get_current_user(
    request: Request,
    authorization: str | None = Header(default=None),
    x_api_key: str | None = Header(default=None),
    db: AsyncSession = Depends(get_db),
) -> User:
    user: User | None = None

    if authorization and authorization.lower().startswith("bearer "):
        token = authorization.split(" ", 1)[1]
        try:
            payload = decode_token(token)
        except ValueError:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
        user_id = int(payload.get("sub", 0))
        user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    elif x_api_key:
        prefix = x_api_key.split("_", 1)[0] if "_" in x_api_key else x_api_key[:4]
        rows = (await db.execute(select(ApiKey).where(ApiKey.prefix == prefix, ApiKey.is_active == True))).scalars().all()
        for row in rows:
            if verify_api_key(x_api_key, row.hashed_key):
                user = (await db.execute(select(User).where(User.id == row.user_id))).scalar_one_or_none()
                break

    if not user or not user.is_active:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")
    request.state.user_id = user.id
    return user


def require_role(role: Role):
    async def _checker(user: User = Depends(get_current_user)) -> User:
        if not role_satisfies(user.role, role) and not user.is_superuser:
            raise HTTPException(status.HTTP_403_FORBIDDEN, f"Requires role >= {role.value}")
        return user
    return _checker
