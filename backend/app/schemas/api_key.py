from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ApiKeyCreate(BaseModel):
    name: str


class ApiKeyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    prefix: str
    last_used_at: datetime | None
    is_active: bool
    created_at: datetime


class ApiKeyCreated(ApiKeyOut):
    key: str  # raw key shown once
