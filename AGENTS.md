# AGENTS Guidelines for This Repository

## 0. Session Startup - Read SESSION-SHARED.md First

Before doing any work at the start of each session, you must read
`SESSION-SHARED.md` in the repository root. It contains shared context carried
over between sessions, including:

- FCC (Free Claude Code) provider status, model fallbacks, and rate limits
- Video production pipeline details (ExplainerVertical)
- Article/video correspondence (`docs/_data/videos.yml`)
- Translation glossary (`docs/_data/glossary.yml`) and untranslatable terms
- Translation fallback rules (language-specific UI → en.yml → ja.yml)
- Known issues and next moves

If `SESSION-SHARED.md` has been updated since your last session, read it again
before starting work.

## 1. Use the Development Server, **not** `npm run build`

* **Always use `npm run dev` (or `pnpm dev`, `yarn dev`, etc.)** while iterating on the
  application.  This starts Next.js in development mode with hot-reload enabled.
* **Do _not** run `npm run build` inside the agent session.**  Running the production build command switches the `.next` folder to production assets which disables hot reload and can leave the development server in an inconsistent state.  If a production build is required, do it outside of the interactive agent workflow.

## 2. Keep Dependencies in Sync

If you add or update dependencies remember to:

1. Update the appropriate lockfile (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`).
2. Re-start the development server so that Next.js picks up the changes.

## 3. Coding Conventions

* Prefer TypeScript (`.tsx`/`.ts`) for new components and utilities.
* Co-locate component-specific styles in the same folder as the component when
  practical.

## 4. Useful Commands Recap

| Command            | Purpose                                            |
| ------------------ | -------------------------------------------------- |
| `npm run dev`      | Start the Next.js dev server with HMR.             |
| `npm run lint`     | Run ESLint checks.                                 |
| `npm run test`     | Execute the test suite (if present).               |
| `npm run build`    | **Production build – _do not run during agent sessions_** |

---

Following these practices ensures that the agent-assisted development workflow stays
fast and dependable.  When in doubt, restart the dev server rather than running the production build.

## 5. Key Markdown Files to Check at Session Start

The following files in the repository root are important references. Review them
as needed at the start of each session:

| File | Size | Purpose |
|------|------|---------|
| `SESSION-SHARED.md` | ~47KB | Session-shared memo. FCC provider status, model fallbacks, rate limits, video pipeline, article/video correspondence, known issues, next moves. **Must read first every session.** |
| `STATE.md` | ~226KB | Application state and working context |
| `ADS.md` | ~753KB | Advertising configuration and affiliate links |
| `HANDOFF.md` | ~73KB | Handoff notes between sessions/assistants |
| `AD_LIST.md` | ~14.6KB | Ad affiliate link list |
| `SNS_INFO.md` | ~9.3KB | SNS account and posting information |
| `SEO_INDEX_CHECK.md` | ~15.4KB | SEO index verification records |
| `I18N.md` | ~12.5KB | Internationalization and translation plan |
| `README.md` | ~8.7KB | Repository overview |
| `LOOP.md` | ~4.1KB | Loop Blog description |
| `PROMOTION.md` | ~6.2KB | Promotion campaign notes |
| `IDEAS.md` | ~6KB | Idea notes |
| `FA-STATUS.md` | ~5.2KB | FA (free AI) service status |
