from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CVEOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    cve_id: str
    description: str
    cvss_v3: float | None
    severity: str | None
    vendor: str | None
    product: str | None
    references: list[str] | None = None
    kev: bool
    published_at: datetime | None
