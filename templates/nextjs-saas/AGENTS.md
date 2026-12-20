# AGENTS.md - Next.js & TypeScript Production Rules

## Key Commands
- **Install:** `pnpm install` (Never use `npm` or `yarn`)
- **Typecheck & Lint:** `pnpm lint && pnpm tsc --noEmit`
- **Test:** `pnpm test -- --watchAll=false`

## Architecture & Code Style
- Use Next.js App Router (`src/app/`) and React Server Components by default.
- Add `'use client'` only when browser hooks (`useState`, `useEffect`) or event listeners are strictly required.
- Enable TypeScript strict mode; never use `any` types.
- Style components exclusively with Tailwind CSS utility classes.

## Context & Token Discipline
- Cap terminal command outputs (`head -c 4000` or `tail -c 4000`) when reading logs or large files to preserve context window.
- Never dump entire lockfiles (`pnpm-lock.yaml`) or `.next/` build folders into context.

## Boundaries
- **Always:** Run typecheck and lint before finishing a task.
- **Ask First:** Before modifying `package.json`, `next.config.ts`, or database schemas.
- **Never:** Read, modify, or expose `.env` files or API secrets.
