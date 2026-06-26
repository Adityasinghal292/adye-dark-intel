from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict


class IOCOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    value: str
    type: str
    source: str
    risk_score: float
    tags: list[str] | None = None
    first_seen: datetime
    last_seen: datetime
    meta: dict[str, Any] | None = None


class IOCCreate(BaseModel):
    value: str
    type: str
    source: str = "manual"
    risk_score: float = 0.0
    tags: list[str] | None = None
    meta: dict[str, Any] | None = None
