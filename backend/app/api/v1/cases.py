"""Case management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_role
from app.core.rbac import Role
from app.db.session import get_db
from app.models import Case, CaseNote, User
from app.schemas.case import CaseCreate, CaseOut, CaseNoteCreate, CaseNoteOut

router = APIRouter(prefix="/cases", tags=["cases"])


@router.get("", response_model=list[CaseOut])
async def list_cases(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    rows = (await db.execute(select(Case).where(Case.user_id == user.id)
                             .order_by(Case.created_at.desc()))).scalars().all()
    return rows


@router.post("", response_model=CaseOut, status_code=201)
async def create_case(payload: CaseCreate, db: AsyncSession = Depends(get_db),
                      user: User = Depends(require_role(Role.ANALYST))):
    row = Case(user_id=user.id, **payload.model_dump())
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


@router.get("/{case_id}", response_model=CaseOut)
async def get_case(case_id: int, db: AsyncSession = Depends(get_db),
                   user: User = Depends(get_current_user)):
    row = (await db.execute(select(Case).where(Case.id == case_id, Case.user_id == user.id))).scalar_one_or_none()
    if not row:
        raise HTTPException(404, "Not found")
    return row


@router.post("/{case_id}/notes", response_model=CaseNoteOut, status_code=201)
async def add_note(case_id: int, payload: CaseNoteCreate, db: AsyncSession = Depends(get_db),
                   user: User = Depends(require_role(Role.ANALYST))):
    case = (await db.execute(select(Case).where(Case.id == case_id, Case.user_id == user.id))).scalar_one_or_none()
    if not case:
        raise HTTPException(404, "Case not found")
    note = CaseNote(case_id=case.id, user_id=user.id, body=payload.body)
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note
