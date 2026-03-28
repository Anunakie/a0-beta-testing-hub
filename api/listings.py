"""Beta Testing Hub API handler."""
from __future__ import annotations

from helpers.api import ApiHandler, Input, Output, Request
from usr.plugins.beta_testing_hub.helpers.storage import (
    get_all_listings,
    create_listing,
    increment_signups,
    delete_listing,
)


class BetaHubListings(ApiHandler):
    """CRUD API for Beta Testing Hub app listings."""

    async def process(self, input: Input, request: Request) -> Output:
        action = input.get("action", "")

        try:
            if action == "list":
                return self._list(input)
            elif action == "create":
                return self._create(input)
            elif action == "signup":
                return self._signup(input)
            elif action == "delete":
                return self._delete(input)
            else:
                return {"success": False, "error": f"Unknown action: {action}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _list(self, input: Input) -> dict:
        category = input.get("category", "") or ""
        platform = input.get("platform", "") or ""
        listings = get_all_listings(category=category, platform=platform)
        return {"success": True, "listings": listings}

    def _create(self, input: Input) -> dict:
        name = (input.get("name") or "").strip()
        beta_url = (input.get("beta_url") or "").strip()
        if not name:
            return {"success": False, "error": "App name is required."}
        if not beta_url:
            return {"success": False, "error": "Beta signup URL is required."}

        # Validate URL format
        if not beta_url.startswith(("http://", "https://")):
            return {"success": False, "error": "Beta URL must start with http:// or https://"}

        platforms = input.get("platform", [])
        if isinstance(platforms, str):
            platforms = [p.strip() for p in platforms.split(",") if p.strip()]

        tags_raw = input.get("tags", [])
        if isinstance(tags_raw, str):
            tags_raw = [t.strip() for t in tags_raw.split(",") if t.strip()]

        listing = create_listing({
            "name": name,
            "tagline": input.get("tagline", ""),
            "description": input.get("description", ""),
            "category": input.get("category", "Other"),
            "platform": platforms,
            "beta_url": beta_url,
            "app_url": input.get("app_url", ""),
            "developer": input.get("developer", "Anonymous"),
            "testers_needed": input.get("testers_needed", 10),
            "tags": tags_raw,
            "icon": input.get("icon", "🚀"),
        })
        return {"success": True, "listing": listing}

    def _signup(self, input: Input) -> dict:
        listing_id = input.get("listing_id", "")
        if not listing_id:
            return {"success": False, "error": "listing_id is required."}
        ok = increment_signups(listing_id)
        if not ok:
            return {"success": False, "error": "Listing not found."}
        return {"success": True}

    def _delete(self, input: Input) -> dict:
        listing_id = input.get("listing_id", "")
        if not listing_id:
            return {"success": False, "error": "listing_id is required."}
        ok = delete_listing(listing_id)
        if not ok:
            return {"success": False, "error": "Listing not found."}
        return {"success": True}
