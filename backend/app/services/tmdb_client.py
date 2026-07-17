"""
TMDB API client — thin async wrapper using httpx.

All requests use the Read Access Token (Bearer auth).
Base URL and token are loaded from settings so they're never hardcoded here.
"""

from typing import Any

import httpx

from app.core.config import get_settings

settings = get_settings()

_HEADERS = {
    "Authorization": f"Bearer {settings.tmdb_read_access_token}",
    "accept": "application/json",
}


async def search(query: str, page: int = 1) -> list[dict[str, Any]]:
    """
    Search TMDB for movies matching `query`.

    Returns the raw list of movie result dicts from TMDB's response.
    Raises httpx.HTTPStatusError on non-2xx responses.
    """
    # TODO (Step 2): implement
    raise NotImplementedError("TMDB search not yet wired up.")


async def get_movie(tmdb_id: int) -> dict[str, Any]:
    """
    Fetch full movie details from TMDB by ID.

    Returns the raw TMDB movie dict.
    Raises httpx.HTTPStatusError on non-2xx responses.
    """
    # TODO (Step 2): implement
    raise NotImplementedError("TMDB get_movie not yet wired up.")
