# GIBS Frontend

The Goshen International Business School website is a static React application built with React 19, TypeScript 5.9, Vite 7, and Tailwind CSS 4. It has no runtime API or database. The custom router maps URL paths to React pages, and Vercel serves generated static HTML shells for public routes.

Start with [AGENTS.md](AGENTS.md) before changing code. It is the current source of repository workflow, content, testing, and release instructions. Files in `docs/audits/`, `docs/responsive/`, and older project notes are historical context, not current operating instructions.

## Quick start

Use Node.js 24.x (see `.nvmrc` and `package.json`) and Python 3. Install locked dependencies with `npm ci`, then run `npm run dev`.

Before preparing a release, run:

```sh
npm run check:all
npm run qa:browser:dist
npm run test:e2e
```

`npm run build` runs Vite and then `scripts/seo-gen.mjs`; generated shells, sitemap, and AI-discovery documents are written to `dist/`. The build does not update tracked `public/` files. See AGENTS.md for the programme authoring and generated catalogue pipeline, protected files, route inventory, production checks, and safe release steps.

## Historical backend material

`archive/backend/`, `docs/backend/`, and `db/legacy/` contain documentation, experiments, and comparison snapshots. They do not represent a live backend or database. Do not add a backend, database, or external API without a separately approved requirement.
