"""JSON file storage for Beta Testing Hub plugin listings."""
from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "listings.json")


def _load() -> list[dict[str, Any]]:
    path = os.path.abspath(DATA_FILE)
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _save(listings: list[dict[str, Any]]) -> None:
    path = os.path.abspath(DATA_FILE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(listings, f, indent=2, ensure_ascii=False)


def get_all_listings(category: str = "", platform: str = "") -> list[dict[str, Any]]:
    """Return all active listings, optionally filtered."""
    listings = _load()
    result = [l for l in listings if l.get("status") == "active"]
    if category:
        result = [l for l in result if category.lower() in l.get("category", "").lower()]
    if platform:
        result = [l for l in result if any(
            platform.lower() in p.lower() for p in l.get("platform", [])
        )]
    return result


def get_listing(listing_id: str) -> dict[str, Any] | None:
    """Get a single listing by ID."""
    for listing in _load():
        if listing.get("id") == listing_id:
            return listing
    return None


def create_listing(data: dict[str, Any]) -> dict[str, Any]:
    """Create a new listing and return it."""
    listings = _load()
    listing = {
        "id": str(uuid.uuid4()),
        "name": data.get("name", "").strip(),
        "tagline": data.get("tagline", "").strip(),
        "description": data.get("description", "").strip(),
        "category": data.get("category", "Other"),
        "platform": data.get("platform", []),
        "beta_url": data.get("beta_url", "").strip(),
        "app_url": data.get("app_url", "").strip(),
        "developer": data.get("developer", "Anonymous").strip(),
        "testers_needed": int(data.get("testers_needed", 10)),
        "testers_signed": 0,
        "status": "active",
        "tags": data.get("tags", []),
        "icon": data.get("icon", "🚀"),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    listings.append(listing)
    _save(listings)
    return listing


def increment_signups(listing_id: str) -> bool:
    """Increment the testers_signed counter for a listing."""
    listings = _load()
    for listing in listings:
        if listing.get("id") == listing_id:
            listing["testers_signed"] = listing.get("testers_signed", 0) + 1
            _save(listings)
            return True
    return False


def delete_listing(listing_id: str) -> bool:
    """Soft-delete a listing by setting status to inactive."""
    listings = _load()
    for listing in listings:
        if listing.get("id") == listing_id:
            listing["status"] = "inactive"
            _save(listings)
            return True
    return False
