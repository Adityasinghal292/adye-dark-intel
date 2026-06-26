from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CaseCreate(BaseModel):
    title: str
    summary: str | None = None
    severity: str = "medium"


class CaseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    summary: str | None
    severity: str
    status: str
    created_at: datetime
    updated_at: datetime


class CaseNoteCreate(BaseModel):
    body: str


class CaseNoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    case_id: int
    user_id: int
    body: str
    created_at: datetime
