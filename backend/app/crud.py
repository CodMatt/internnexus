from datetime import date, timedelta
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from .models import Internship


MAX_LIMIT = 200


def search_internships(
    db: Session,
    q: str | None = None,
    location: str | None = None,
    category: str | None = None,
    major: str | None = None,
    stipend_type: str | None = None,
    sort: str = "newest",
    limit: int = 50,
    offset: int = 0,
):
    limit = min(limit, MAX_LIMIT)

    stmt = select(Internship)

    if q:
        like = f"%{q}%"
        stmt = stmt.where(
            or_(
                Internship.title.ilike(like),
                Internship.company.ilike(like),
                Internship.description.ilike(like),
            )
        )

    if location:
        stmt = stmt.where(Internship.location.ilike(f"%{location}%"))

    if category:
        stmt = stmt.where(Internship.category == category)

    if major:
        stmt = stmt.where(Internship.major == major)

    if stipend_type:
        stmt = stmt.where(Internship.stipend_type == stipend_type)

    if sort == "oldest":
        stmt = stmt.order_by(Internship.posted_date.asc().nulls_last())
    else:
        stmt = stmt.order_by(Internship.posted_date.desc().nulls_last())

    stmt = stmt.offset(offset).limit(limit)
    return db.execute(stmt).scalars().all()


def latest_internships(db: Session, days: int = 7, limit: int = 50):
    cutoff = date.today() - timedelta(days=days)
    stmt = (
        select(Internship)
        .where(Internship.posted_date >= cutoff)
        .order_by(Internship.posted_date.desc().nulls_last())
        .limit(min(limit, MAX_LIMIT))
    )
    return db.execute(stmt).scalars().all()


def purge_old_internships(db: Session, months: int = 6):
    cutoff = date.today() - timedelta(days=30 * months)
    db.query(Internship).filter(Internship.posted_date < cutoff).delete()
    db.commit()
