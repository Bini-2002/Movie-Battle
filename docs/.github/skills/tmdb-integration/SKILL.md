---
name: tmdb-integration
description: Conventions for calling The Movie Database (TMDB) API in Movie Battle — auth, endpoints used, caching, and error handling. Use when adding movie search, fetching posters or metadata, or touching backend/app/services/tmdb_client.py.
---

## Auth

TMDB uses a Bearer read access token, not the legacy API key query param. Store it as `TMDB_READ_ACCESS_TOKEN` in `.env`, never hardcode it.
```
Authorization: Bearer {token}
```

## Endpoints this project uses

- `GET /search/movie` — title search, used when the user adds a movie to their collection.
- `GET /movie/{id}` — full detail fetch (genres, runtime, release date) once a movie is selected from search results.
- Image base URL comes from `/configuration` — fetch and cache it once at startup, don't call it per-request.

## Caching rule

TMDB data for a movie (poster path, genres, runtime) is copied into our own `movies` table at add-time, not re-fetched on every page load. Treat TMDB as a lookup source only when a movie is added — the app should keep working even if TMDB rate-limits us or a title later disappears from TMDB.

## Error handling

- All TMDB calls live in `backend/app/services/tmdb_client.py`. Nothing else in the codebase calls `httpx`/`requests` against TMDB directly.
- On a TMDB timeout or 5xx, return a clear 502 with a retry-friendly message — don't let it bubble up as an unhandled 500.
- On "movie not found," return an empty search result list rather than raising.

## Rate limits

TMDB allows roughly 50 requests/second, which is generous at this app's scale — no rate limiter needed, but set a short timeout (`httpx.Timeout(5.0)`) so a slow TMDB response can't hang the comparison flow.
