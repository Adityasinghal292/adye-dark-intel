from typing import Any, Literal
from pydantic import BaseModel, Field


SearchType = Literal["all", "domain", "ip", "hash", "email", "url", "cve", "actor", "malware", "asn", "org"]


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=512)
    type: SearchType = "all"
    limit: int = Field(default=25, ge=1, le=200)
    offset: int = Field(default=0, ge=0)
    filters: dict[str, Any] | None = None


class SearchHit(BaseModel):
    value: str
    type: str
    source: str
    risk_score: float = 0.0
    tags: list[str] = []
    meta: dict[str, Any] = {}


class SearchResponse(BaseModel):
    query: str
    total: int
    took_ms: int
    hits: list[SearchHit]
