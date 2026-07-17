---
name: elo-rating-system
description: Elo rating conventions for Movie Battle's ranking algorithm. Use when implementing, modifying, or debugging movie rating updates, comparison logic, or leaderboard sorting.
---

## Elo formula for this project

Movie Battle uses a standard Elo system adapted for movie-vs-movie comparisons.

**Constants**
- Starting rating: `1400` for every newly added movie (not the usual 1500 — keeps early rankings tighter for a small personal collection).
- K-factor: `32` while a movie has fewer than 10 total comparisons ("provisional"), `16` after that. Store a `comparison_count` per movie to decide which K applies.

**Expected score**
```
E_A = 1 / (1 + 10^((R_B - R_A) / 400))
```

**Rating update**
```
R_A_new = R_A + K * (S_A - E_A)
```
`S_A = 1` if movie A won the comparison, `0` if it lost. Ties are not allowed — every comparison forces a winner.

## Rules to follow

- Rating updates for both movies in a comparison happen in the same DB transaction — both change or neither does.
- Clamp ratings at a floor of `100`.
- Round to the nearest integer for display, keep full float precision in the database.
- Every comparison is logged to a `comparisons` table (`movie_a_id`, `movie_b_id`, `winner_id`, `timestamp`). This makes the leaderboard reproducible and lets you recompute all ratings from history if the formula ever changes.

## Where this logic lives

- `backend/app/services/elo.py` — pure functions only (`expected_score`, `update_ratings`). No DB or FastAPI imports here, so it's trivially unit-testable in isolation.
- `backend/app/routers/battle.py` calls the service, persists the result, returns the next pair.

## When asked to write tests for this

Cover: a big rating gap converging slowly when the underdog wins, the provisional K-factor switching correctly at the 10-comparison boundary, and the rating floor clamp.
