from __future__ import annotations

KEYWORDS_CATEGORY = {
    "Engineering": ["engineer", "developer", "backend", "frontend", "full stack", "data", "ai", "ml"],
    "Finance": ["finance", "investment", "bank", "trading", "risk", "audit"],
    "Marketing": ["marketing", "growth", "brand", "content", "social"],
    "Product": ["product", "pm", "product manager"],
    "Design": ["design", "ux", "ui", "graphic", "visual"],
    "Operations": ["operations", "ops", "supply", "logistics", "hr"],
}

KEYWORDS_MAJOR = {
    "Computer Science": ["software", "engineer", "developer", "data", "ai", "ml"],
    "Business": ["business", "product", "operations", "strategy"],
    "Finance": ["finance", "investment", "bank", "trading", "audit"],
    "Engineering": ["engineering", "mechanical", "electrical", "civil"],
    "Design": ["design", "ux", "ui", "graphic", "visual"],
}


def classify(text: str) -> tuple[str | None, str | None, float]:
    text_lower = text.lower()

    category = None
    major = None
    confidence = 0.2

    for cat, keywords in KEYWORDS_CATEGORY.items():
        if any(k in text_lower for k in keywords):
            category = cat
            confidence = 0.6
            break

    for maj, keywords in KEYWORDS_MAJOR.items():
        if any(k in text_lower for k in keywords):
            major = maj
            confidence = max(confidence, 0.6)
            break

    return category, major, confidence
