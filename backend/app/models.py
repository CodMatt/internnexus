from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, Text, Index, Float
from sqlalchemy.sql import func
from .db import Base


class Internship(Base):
    __tablename__ = "internships"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    company = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    category = Column(String(100), nullable=True)
    major = Column(String(100), nullable=True)
    stipend = Column(String(100), nullable=True)
    stipend_type = Column(String(20), nullable=True)
    posted_date = Column(Date, nullable=True)
    source = Column(String(100), nullable=True)
    application_url = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    is_remote = Column(Boolean, default=False)
    classification_confidence = Column(Float, nullable=True)
    date_scraped = Column(DateTime, server_default=func.now())


Index("ix_internships_posted_date", Internship.posted_date)
Index("ix_internships_company", Internship.company)
Index("ix_internships_title", Internship.title)
