"""Bookmarks + notifications."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import Bookmark, Notification, User
from app.schemas.bookmark import BookmarkCreate, BookmarkOut, NotificationOut

router = APIRouter(tags=["user-data"])


@router.get("/bookmarks", response_model=list[BookmarkOut])
async def list_bookmarks(db: AsyncSession = Depends(get_db),
                          user: User = Depends(get_current_user)):
    rows = (await db.execute(
        select(Bookmark).where(Bookmark.user_id == user.id)
        .order_by(Bookmark.created_at.desc())
    )).scalars().all()
    return rows


@router.post("/bookmarks", response_model=BookmarkOut, status_code=201)
async def add_bookmark(payload: BookmarkCreate, db: AsyncSession = Depends(get_db),
                       user: User = Depends(get_current_user)):
    row = Bookmark(user_id=user.id, **payload.model_dump())
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


@router.delete("/bookmarks/{bid}", status_code=204)
async def del_bookmark(bid: int, db: AsyncSession = Depends(get_db),
                       user: User = Depends(get_current_user)):
    row = (await db.execute(select(Bookmark).where(Bookmark.id == bid, Bookmark.user_id == user.id))).scalar_one_or_none()
    if not row:
        raise HTTPException(404, "Not found")
    await db.delete(row); await db.commit()


@router.get("/notifications", response_model=list[NotificationOut])
async def list_notifications(unread_only: bool = False,
                              db: AsyncSession = Depends(get_db),
                              user: User = Depends(get_current_user)):
    stmt = select(Notification).where(Notification.user_id == user.id).order_by(Notification.created_at.desc())
    if unread_only:
        stmt = stmt.where(Notification.read == False)
    return (await db.execute(stmt)).scalars().all()


@router.post("/notifications/{nid}/read", response_model=NotificationOut)
async def mark_read(nid: int, db: AsyncSession = Depends(get_db),
                     user: User = Depends(get_current_user)):
    row = (await db.execute(select(Notification).where(Notification.id == nid, Notification.user_id == user.id))).scalar_one_or_none()
    if not row:
        raise HTTPException(404, "Not found")
    row.read = True
    await db.commit(); await db.refresh(row)
    return row
