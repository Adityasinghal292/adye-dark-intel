from datetime import datetime
from sqlalchemy import String, Integer, DateTime, JSON, Float, func, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class CVERecord(Base):
    __tablename__ = "cves"
    id: Mapped[int] = mapped_column(primary_key=True)
    cve_id: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    description: Mapped[str] = mapped_column(String(4096))
    cvss_v3: Mapped[float | None] = mapped_column(Float, nullable=True, index=True)
    severity: Mapped[str | None] = mapped_column(String(16), nullable=True, index=True)
    vendor: Mapped[str | None] = mapped_column(String(128), nullable=True, index=True)
    product: Mapped[str | None] = mapped_column(String(128), nullable=True, index=True)
    references: Mapped[list | None] = mapped_column(JSON, nullable=True)
    kev: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True, index=True)
    fetched_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
