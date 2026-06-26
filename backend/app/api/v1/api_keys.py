"""API key management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.security import generate_api_key
from app.db.session import get_db
from app.models import ApiKey, User
from app.schemas.api_key import ApiKeyCreate, ApiKeyCreated, ApiKeyOut

router = APIRouter(prefix="/api-keys", tags=["api-keys"])


@router.get("", response_model=list[ApiKeyOut])
async def list_keys(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    rows = (await db.execute(select(ApiKey).where(ApiKey.user_id == user.id))).scalars().all()
    return rows


@router.post("", response_model=ApiKeyCreated, status_code=201)
async def create_key(payload: ApiKeyCreate, db: AsyncSession = Depends(get_db),
                     user: User = Depends(get_current_user)):
    raw, hashed = generate_api_key()
    prefix = raw.split("_", 1)[0]
    row = ApiKey(user_id=user.id, name=payload.name, prefix=prefix, hashed_key=hashed)
    db.add(row)
    await db.commit()
    await db.refresh(row)
    out = ApiKeyCreated.model_validate(row, from_attributes=True)
    out.key = raw
    return out


@router.delete("/{key_id}", status_code=204)
async def revoke_key(key_id: int, db: AsyncSession = Depends(get_db),
                     user: User = Depends(get_current_user)):
    row = (await db.execute(select(ApiKey).where(ApiKey.id == key_id, ApiKey.user_id == user.id))).scalar_one_or_none()
    if not row:
        raise HTTPException(404, "Not found")
    row.is_active = False
    await db.commit()
