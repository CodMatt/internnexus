import argparse
from datetime import datetime

from .db import Base, engine, get_db
from .models import Internship
from .classifier import classify
from .ingest import infer_stipend_type, parse_date
from .scrapers.indeed_sg import fetch_indeed_listings, to_records


def map_record(record: dict) -> dict:
    title = record.get("title", "").strip()
    company = record.get("company", "").strip()
    location = record.get("location", "").strip()
    description = record.get("description")

    text_for_classify = f"{title} {description or ''}"
    category, major, confidence = classify(text_for_classify)

    stipend = record.get("stipend")
    stipend_type = record.get("stipend_type") or infer_stipend_type(stipend)

    return {
        "title": title,
        "company": company,
        "location": location,
        "category": record.get("category") or category,
        "major": record.get("major") or major,
        "stipend": stipend,
        "stipend_type": stipend_type,
        "posted_date": parse_date(record.get("posted_date")),
        "source": record.get("source"),
        "application_url": record.get("application_url", "").strip(),
        "description": description,
        "is_remote": record.get("is_remote"),
        "classification_confidence": confidence,
        "date_scraped": datetime.utcnow(),
    }


def insert_records(db, records: list[dict]):
    created = 0
    for record in records:
        if not record.get("title") or not record.get("company") or not record.get("application_url"):
            continue
        mapped = map_record(record)
        db.add(Internship(**mapped))
        created += 1
    db.commit()
    return created


def main():
    parser = argparse.ArgumentParser(description="Scrape Indeed SG internships")
    parser.add_argument("--query", default="intern", help="Search query")
    parser.add_argument("--location", default="Singapore", help="Location filter")
    parser.add_argument("--pages", type=int, default=1, help="Number of pages to scrape")
    args = parser.parse_args()

    Base.metadata.create_all(bind=engine)

    try:
        listings = fetch_indeed_listings(query=args.query, location=args.location, pages=args.pages)
    except Exception as exc:
        print(f"Scrape failed: {exc}")
        print("Tip: Indeed may block automated requests. Set INDEED_USER_AGENT and INDEED_COOKIE in your env.")
        raise
    records = to_records(listings)

    with get_db() as db:
        created = insert_records(db, records)

    print(f"Scraped {len(records)} listings, inserted {created}")


if __name__ == "__main__":
    main()
