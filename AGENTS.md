# Repository instructions for developers and coding agents

Read this file before editing. Keep changes narrow, preserve the existing visual design and custom router, and inspect `git status` and the diff before touching files. Never reset, clean, stash, or discard work that predates your task.

## Architecture and directory map

- `src/main.tsx` mounts the application; `src/App.tsx` resolves routes and app-wide chrome.
- `src/pages/` contains route-level React pages. `src/components/` contains shared UI and chrome. `src/sections/` contains homepage and institutional page sections.
- `src/lib/` contains routing, content policy, data access, date handling, SEO helpers, and other shared logic. `src/types/` contains TypeScript data models.
- `public/` contains static assets and tracked development fallback documents. Do not let build scripts rewrite these files.
- `scripts/seo-gen.mjs` creates static HTML shells and generated SEO/discovery output under `dist/` after Vite builds. `dist/` is disposable generated output and is not the place to author content.
- `scripts/qa/` contains catalogue, content, SEO, browser, accessibility, and regression checks. `.github/workflows/ci.yml` is the CI entry point.
- `archive/`, `db/legacy/`, and dated audit/report documents are historical. They are not active application or content sources.

The app is a static React site with a custom path router. It has no active API or database. Vercel serves the Vite output in `dist/`; `vercel.json` defines the build output, canonical-host redirect, response headers, and filesystem routing. Do not change Vercel settings or deploy without explicit authorization.

## Programme content authoring and generation

There is one programme catalogue pipeline:

1. Authoring records live as Python literals in `scripts/generate_gibs_data.py` (`local_raw` and `foreign_raw`). Edit programme title, category, fee, audience, destination, or schedule there, subject to the protected-file rule below.
2. `scripts/generate_data_ts.py` converts those records to the runtime TypeScript catalogue. This generator is protected; do not edit or run it for this task unless explicitly authorized.
3. `src/lib/data.ts` is the runtime catalogue consumed by React and the SEO generator. It is generated output and protected. Do not hand-edit it or create a competing catalogue.
4. `scripts/import/export_snapshot.py` derives/validates the legacy QA snapshot. `scripts/qa/generator_drift_check.py`, `scripts/qa/catalogue_integrity.cjs`, and `scripts/import/export_snapshot.py --check` validate the Python source, runtime output, and snapshot. The snapshot is a comparison artifact, not an authoring source.

The verified authoring path is currently frozen by protected-file requirements. If a content correction requires changing the protected Python generator or runtime catalogue, stop before editing and report the exact blocker. Do not invent a second catalogue to bypass it.

Supplementary copy lives in `src/lib/programme-content.ts`. It is a separate, optional layer, not another catalogue. All 10 seeded programme records and 15 seeded category introductions are pending verification. Only a record explicitly marked `approved` may replace catalogue narrative in React or generated HTML. Do not mark content approved without a documented GIBS syllabus/owner approval and a traceable evidence reference in its `source` field. Pending or draft copy must not appear in rendered pages, JSON-LD, sitemap text, or AI-discovery output.

Schedules are shared between React and SEO generation through `src/lib/scheduleDates.mjs` (TypeScript declaration: `.d.mts`, React wrapper: `src/lib/suppressExpiredDates.ts`). The current catalogue calendar is 2027; yearless date ranges resolve to 2027. Keep current/future sessions, remove expired sessions, and do not invent dates when none are supplied. Update the deterministic schedule regression tests when changing this behavior.

## Institutional claims and locations

Do not describe CAC corporate registration as educational accreditation or degree-awarding authority. CMD, ITF, NSITF, technical partnership, international-centre history, domestic-centre status, and facility-capacity claims need current supporting evidence before being stated as verified. Where evidence is unavailable, omit the claim or state that it needs confirmation; do not turn historical material into a current certification.

`CAMPUS_LOCATIONS` and `INSTITUTIONAL_DATA` are inside protected `src/lib/data.ts`. React's About page and `LocationDetail` read campus names, addresses, facilities, and highlights from that catalogue. The concierge reply uses those same campus records. `scripts/seo-gen.mjs` parses `CAMPUS_LOCATIONS` for location shells and JSON-LD; it holds only the route slug mapping separately. Page-specific images and visual layout stay in `LocationDetail`. Do not add another independent facts catalogue.

## News & media coverage

`src/lib/mediaCoverage.mjs` is the authoritative record for media publication attribution, headline, month-level publication date, summary, source URL, and paraphrase of the CEO statements. The News & Media page, homepage feature, search index, generated static HTML, sitemap route, and NewsArticle JSON-LD use this record. The source article remains at its original Leadership Newspaper URL; do not imply GIBS published the original report, add an unverified exact day, invent a quote, or assign an article image.

`STATIC_PAGES` inside the protected catalogue contains retired as well as active links. `src/lib/activeStaticRoutes.ts` is the current allowlist used by search; the route-authority test requires every allowlisted page to exist in both the custom router and SEO shell inventory. Do not add retired routes back to search or the sitemap to make a stale catalogue link appear valid.

`public/llms.txt` and `public/.well-known/llms.txt` are byte-identical tracked development fallback copies. The build generator creates the production discovery documents in `dist/` and must not write back to `public/`. Keep the two fallback files identical and update their wording when the generated policy changes. Canonical production host: `https://gibs.com.ng`.

## Protected files

Do not edit these files:

- `src/lib/data.ts` — current protected baseline after the authorized 2027 catalogue migration: `71f06ee3379b3b091d71dd6d3758c2c3a37d4c15564c59f7799cefa13000d96a`.
- `scripts/generate_data_ts.py` — current protected baseline: `cc525237cd4867f81d9144afbfe110bba1e79eac74a8c9840c7e0b3a63bb5180`.
- `src/types/data.ts` — current protected baseline: `37e8e6d5bb9fe6be6b96eda0d1de1eb9c93b80690728f682c0b50dcdf39ad867`. The historical task-supplied value omitted the `9` before `3`; do not edit the file to match it.

`src/lib/data.ts` and `scripts/generate_data_ts.py` were already changed before the current audit. The protected-file QA check pins their current bytes. Treat those existing changes as preserved work; do not regenerate or hand-edit the runtime catalogue without explicit authorization.

`scripts/qa/protected_files_check.mjs` pins the actual starting bytes to prevent accidental edits and documents the mismatch. Do not “fix” the mismatch by modifying the protected file.

## Generated files and SEO behavior

- `npm run build` executes Vite then `scripts/seo-gen.mjs` then `scripts/qa/seo_shell_metadata_check.mjs`.
- Vite copies `public/` into the output. SEO generation then writes route shells, sitemap, `llms.txt`, and `.well-known/llms.txt` under `dist/`.
- Normal build output belongs only in `dist/`. Do not write generated output to tracked source files. Use `GIBS_DIST_DIR=/tmp/gibs-dist npm run build` to validate without replacing a local `dist/` directory.
- Sitemap route entries are generated from the SEO generator's route inventory. Do not add a URL to the sitemap unless the custom router serves a real route. `public/sitemap.xml` is a development fallback; production sitemap output is generated from routes.
- Canonical tags and JSON-LD must use `https://gibs.com.ng`. Metadata descriptions must describe the matching React page and only include supported facts.
- `robots.txt` remains the tracked crawler policy. Keep sitemap location consistent with the canonical host.

## Validation and tests

Use Node.js 24.x (`.nvmrc`, `package.json`, and Vercel runtime) and Python 3. Install dependencies reproducibly with `npm ci` from the committed lockfile. Do not install or remove dependencies without an explicit need.

Required local release checks:

```sh
npm run check:all
npm run qa:browser:dist
npm run test:e2e
```

`check:all` runs TypeScript, protected-file and content tests, catalogue integrity, catalogue/snapshot parity, build, SEO-shell metadata checks, and content QA. Browser regression includes Chromium checks; `CHROMIUM_PATH` can select a local browser. CI runs these same checks using Node 24. Do not call a release verified from a successful TypeScript check or build alone.

When changing SEO/location/content generation, compare the React route and generated `dist/<route>/index.html`, root sitemap entries, robots policy, root and `.well-known` AI-discovery files, canonical URLs, and JSON-LD. The browser suite checks 320, 390, 768, 1024, 1440, and 1920 px in CI; inspect console and failed network requests.

## Safe release and production verification

1. Start by recording branch, `git rev-parse HEAD`, `git status --short`, and protected-file SHA-256 hashes. Read every existing diff before changing overlapping files.
2. Make one cohesive change. Keep unrelated work intact and do not commit it on the user's behalf.
3. Run all required validation. Review `git diff --check`, `git diff --stat`, and the full diff. Confirm protected hashes and the original worktree edits remain present.
4. A release must identify the exact source commit. Use the Vercel deployment's Git commit metadata and compare the deployed build output with that commit; record the deployment URL and commit SHA in the release record. If Vercel does not expose the source commit, do not claim source/deployment parity.
5. After an authorized deployment, verify the production canonical URL, representative route HTML, title/description/canonical/schema, sitemap, robots, and both AI-discovery URLs against the exact release commit. No deployment or Vercel setting change is authorized by this repository documentation alone.

Common mistakes: editing `src/lib/data.ts` as if it were authored source; approving editorial drafts without evidence; treating `dist/` as source; assuming Vite alone generates SEO shells; believing `npm run build` may update tracked `public/`; adding obsolete `STATIC_PAGES` links to navigation or the sitemap; relying on old audit documents over this file; and deploying without recording a commit SHA.
