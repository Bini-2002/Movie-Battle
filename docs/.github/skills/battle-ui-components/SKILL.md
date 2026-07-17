---
name: battle-ui-components
description: React component and state conventions for the movie comparison ("battle") screen. Use when building or editing the comparison card UI, the pick animation, or battle flow state.
---

## Component structure

- `BattleCard` — a single movie's poster + title + metadata. Pure presentational, takes `movie` and `onPick` as props. No data fetching inside it.
- `BattleScreen` — owns the current pair of movies, calls the pick handler, requests the next pair after a short transition delay.
- `Leaderboard` — a separate route/page, reads ratings sorted descending. Not part of the battle flow.

## State management

Keep this small: React's built-in `useState`/`useReducer` is enough for a 2–3 day project. Don't add Redux or Zustand — it's scope creep that doesn't add to the portfolio story, and it's a fair question an interviewer might poke at ("why did this need global state?").

## Animation

When a card is picked:
1. The winning card scales up slightly; the losing card fades/slides out.
2. The next pair fades in.

Use CSS transitions (Tailwind's `transition-transform`, `transition-opacity`) rather than pulling in a full animation library — keeps the bundle small and gives you a clean answer if asked about the tradeoff in an interview.

## Accessibility

Both cards must be reachable and pickable via keyboard (Tab + Enter), not just click. It's a cheap, visible detail that stands out in a portfolio review.
