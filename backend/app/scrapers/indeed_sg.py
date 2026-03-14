import os
import time
import random
from dataclasses import dataclass
from typing import Iterable

import requests
from bs4 import BeautifulSoup


@dataclass
class IndeedListing:
    title: str
    company: str
    location: str
    application_url: str
    posted_date: str | None
    source: str
    description: str | None = None


DEFAULT_BASE_URL = "https://sg.indeed.com"
DEFAULT_USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"


def build_headers(base_url: str):
    user_agent = os.getenv("INDEED_USER_AGENT", DEFAULT_USER_AGENT)
    cookie = os.getenv("INDEED_COOKIE")
    headers = {
        "User-Agent": user_agent,
        "Accept-Language": "en-SG,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Referer": base_url,
        "Connection": "keep-alive",
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
    }
    if cookie:
        headers["Cookie"] = cookie
    return headers


def build_search_url(query: str, location: str, start: int, base_url: str):
    q = requests.utils.quote(query)
    l = requests.utils.quote(location)
    return f"{base_url}/jobs?q={q}&l={l}&start={start}"


def parse_job_cards(html: str, base_url: str) -> list[IndeedListing]:
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.select("a.tapItem")
    results: list[IndeedListing] = []

    for card in cards:
        title_el = card.select_one("h2.jobTitle")
        title = title_el.get_text(strip=True) if title_el else ""

        company_el = card.select_one("span.companyName")
        company = company_el.get_text(strip=True) if company_el else ""

        location_el = card.select_one("div.companyLocation")
        location = location_el.get_text(strip=True) if location_el else ""

        date_el = card.select_one("span.date")
        posted_date = date_el.get_text(strip=True) if date_el else None

        href = card.get("href") or ""
        application_url = href
        if href.startswith("/"):
            application_url = f"{base_url}{href}"

        if title and company and application_url:
            results.append(
                IndeedListing(
                    title=title,
                    company=company,
                    location=location or "Singapore",
                    application_url=application_url,
                    posted_date=posted_date,
                    source="Indeed",
                )
            )

    return results


def fetch_indeed_listings(
    query: str = "intern",
    location: str = "Singapore",
    pages: int = 1,
    base_url: str = DEFAULT_BASE_URL,
    delay_range: tuple[float, float] = (1.0, 2.0),
) -> list[IndeedListing]:
    session = requests.Session()
    session.headers.update(build_headers(base_url))

    all_results: list[IndeedListing] = []

    for page in range(pages):
        start = page * 10
        url = build_search_url(query, location, start, base_url)
        response = session.get(url, timeout=20)
        if response.status_code == 403:
            raise requests.HTTPError(
                "Indeed blocked this request (HTTP 403). "
                "Try setting INDEED_USER_AGENT and INDEED_COOKIE in your environment, "
                "or reduce pages and increase delay.",
                response=response,
            )
        response.raise_for_status()

        page_results = parse_job_cards(response.text, base_url)
        all_results.extend(page_results)

        time.sleep(random.uniform(*delay_range))

    return all_results


def to_records(listings: Iterable[IndeedListing]):
    records = []
    for item in listings:
        records.append(
            {
                "title": item.title,
                "company": item.company,
                "location": item.location,
                "posted_date": item.posted_date,
                "source": item.source,
                "application_url": item.application_url,
                "description": item.description,
            }
        )
    return records
