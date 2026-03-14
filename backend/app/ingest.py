import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from dateutil import parser as date_parser
from sqlalchemy.orm import Session

from .db import Base, engine, get_db
from .models import Internship
from .classifier import classify


REQUIRED_FIELDS = ["title", "company", "location", "application_url"]


def parse_date(value: str | None):
    if not value:
        return None
    try:
        return date_parser.parse(value).date()
    except Exception:
        return None


def normalize_bool(value: str | None):
    if value is None:
        return None
    v = str(value).strip().lower()
    if v in ["true", "yes", "1"]:
        return True
    if v in ["false", "no", "0"]:
        return False
    return None


def infer_stipend_type(stipend: str | None):
    if not stipend:
        return None
    v = stipend.lower()
    if "unpaid" in v:
        return "unpaid"
    if "paid" in v:
        return "paid"
    if any(ch.isdigit() for ch in v):
        return "paid"
    return None


def map_record(record: dict) -> dict:
    title = record.get("title", "").strip()
    company = record.get("company", "").strip()
    location = record.get("location", "").strip()
    description = record.get("description")

    text_for_classify = f"{title} {description or ''}"
    category, major, confidence = classify(text_for_classify)

    stipend = record.get("stipend")
    stipend_type = record.get("stipend_type") or infer_stipend_type(stipend)

    is_remote = normalize_bool(record.get("is_remote"))
    if is_remote is None and "remote" in location.lower():
        is_remote = True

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
        "is_remote": is_remote,
        "classification_confidence": confidence,
        "date_scraped": datetime.utcnow(),
    }


def load_records(file_path: Path):
    if file_path.suffix.lower() == ".csv":
        with file_path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    if file_path.suffix.lower() == ".json":
        with file_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            if isinstance(data, dict) and "items" in data:
                return data["items"]

    raise ValueError("Unsupported file format. Use .csv or .json")


def validate(record: dict):
    missing = [f for f in REQUIRED_FIELDS if not record.get(f)]
    return missing


def insert_records(db: Session, records: list[dict]):
    created = 0
    for record in records:
        missing = validate(record)
        if missing:
            continue
        mapped = map_record(record)
        db.add(Internship(**mapped))
        created += 1
    db.commit()
    return created


def main():
    parser = argparse.ArgumentParser(description="Import internship listings from CSV/JSON")
    parser.add_argument("--file", required=True, help="Path to CSV or JSON file")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        raise FileNotFoundError(file_path)

    Base.metadata.create_all(bind=engine)

    records = load_records(file_path)
    with get_db() as db:
        created = insert_records(db, records)

    print(f"Imported {created} listings")


if __name__ == "__main__":
    main()
