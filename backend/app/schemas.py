from datetime import date, datetime
from pydantic import BaseModel
from typing import Optional


class InternshipBase(BaseModel):
    title: str
    company: str
    location: str
    category: Optional[str] = None
    major: Optional[str] = None
    stipend: Optional[str] = None
    stipend_type: Optional[str] = None
    posted_date: Optional[date] = None
    source: Optional[str] = None
    application_url: str
    description: Optional[str] = None
    is_remote: Optional[bool] = None
    classification_confidence: Optional[float] = None


class InternshipCreate(InternshipBase):
    pass


class InternshipRead(InternshipBase):
    id: int
    date_scraped: Optional[datetime] = None

    class Config:
        from_attributes = True
