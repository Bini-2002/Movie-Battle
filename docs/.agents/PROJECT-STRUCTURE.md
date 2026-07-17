# Movie Battle — starting structure

## 1. Where these skill files go

```
movie-battle/                          ← your new repo root
├── .claude/
│   └── skills/                        ← ALREADY INCLUDED in this package, keep as-is
│       ├── elo-rating-system/SKILL.md
│       ├── tmdb-integration/SKILL.md
│       └── battle-ui-components/SKILL.md
```

Just copy the `.claude/` folder from this package straight into your new repo root and `git add` it like any other file — that's what makes it a *project* skill: committed, versioned, and available to anyone (including future-you) who opens Claude Code in this repo.

The `personal-skills-COPY-TO-HOME/` folder in this package is **not** meant to live in the repo. Move each subfolder into `~/.claude/skills/` on your machine instead:

```bash
mkdir -p ~/.claude/skills
cp -r personal-skills-COPY-TO-HOME/python-fastapi-standards ~/.claude/skills/
cp -r personal-skills-COPY-TO-HOME/react-frontend-standards ~/.claude/skills/
```

Once they're there, they quietly apply to *every* project you open Claude Code in — Movie Battle, Afri-Verify, your next one — not just this repo. You only set them up once.

## 2. Recommended repo layout (build this next)

```
movie-battle/
├── .claude/skills/           ← from step 1
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/              # config.py, security.py
│   │   ├── db/                # session.py, base.py
│   │   ├── models/            # SQLAlchemy: Movie, Comparison
│   │   ├── schemas/           # Pydantic request/response models
│   │   ├── routers/           # movies.py, battle.py, leaderboard.py
│   │   └── services/
│   │       ├── elo.py         # pure Elo math — see elo-rating-system skill
│   │       └── tmdb_client.py # see tmdb-integration skill
│   ├── tests/
│   ├── requirements.txt
│   ├── .env.example           # TMDB_READ_ACCESS_TOKEN=, DATABASE_URL=
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/                # movies.ts, battle.ts, client.ts
│   │   ├── components/         # BattleCard.tsx, Leaderboard.tsx
│   │   ├── pages/               # BattlePage.tsx, LeaderboardPage.tsx
│   │   ├── hooks/
│   │   └── App.tsx
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml          # postgres + backend + frontend
├── README.md
└── .gitignore
```

## 3. Suggested build order (fits a 2–3 day weekend project)

1. **Backend skeleton** — FastAPI app, PostgreSQL via Docker, `movies` and `comparisons` tables.
2. **TMDB search + add-movie endpoint** — this is where the `tmdb-integration` skill kicks in.
3. **Elo service + `/battle/next` and `/battle/pick` endpoints** — pure functions first, unit tests, then wire to the DB. `elo-rating-system` skill covers this.
4. **Frontend: BattleScreen + BattleCard** — get two cards rendering with real data before touching animation.
5. **Pick animation + keyboard support** — `battle-ui-components` skill covers this.
6. **Leaderboard page.**
7. **Polish pass**: README with a GIF of the battle screen, empty/loading states, deploy (Vercel for frontend, Railway/Render for backend + Postgres).

## 4. One assumption I made

This structure assumes FastAPI + PostgreSQL + React/TypeScript/Tailwind — your established stack from Ethronics and Gada. If you'd rather use this project to push your Go learning instead, say so and I'll rewrite `tmdb-integration` and the backend layout in `python-fastapi-standards` accordingly — the Elo and UI skills stay the same either way.
