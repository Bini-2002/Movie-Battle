---
name: react-frontend-standards
description: My personal React/TypeScript frontend conventions. Applies across all my React projects — component style, folder layout, styling approach, and API client pattern.
---

## Conventions

- Functional components with hooks only. No class components.
- TypeScript with `strict: true`. Props typed with an explicit `interface`, not inline object types, for anything reused more than once.
- Styling: Tailwind utility classes. Avoid separate CSS files unless doing something Tailwind genuinely can't express.
- One component per file, colocated with its own types when they're component-specific.

## Folder layout

```
src/
├── api/          # one file per backend resource, thin fetch wrappers, typed responses
├── components/    # reusable, presentational
├── pages/          # route-level components, own the data fetching
├── hooks/          # shared custom hooks
└── App.tsx
```

## API client pattern

- All `fetch` calls go through `src/api/`, never inline inside a component.
- Centralize the base URL and error handling (non-2xx → throw a typed `ApiError`) in one `client.ts` that other API files import.

## Before calling a feature done

- No console errors or warnings in the browser console.
- Works with keyboard navigation, not just mouse.
- Loading and error states are handled, not just the happy path — an unhandled fetch failure looks unfinished in a demo, even on a portfolio project.
