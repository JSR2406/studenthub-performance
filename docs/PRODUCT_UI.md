# StudentHub product UI review

A warm notebook-like paper experience with an indigo/brown palette, original folded-book mark, editorial type, meaningful information density and responsive routes. The landing page reflects the actual two synthetic course records; the overview displays derived synthetic totals; the catalog adds local title/code filtering, empty state and reset. Private records, grades, enrollment, group functions and personal analytics remain unavailable. We did not change backend or authorization.

Design references: [MyStudyLife's planner tour](https://mystudylife.com/tour/) informed the course/term hierarchy; [RemNote's Flashcard Home](https://help.remnote.com/en/articles/7925835-the-flashcard-home) informed the focus on the next task and compact overview. No third-party visuals, fonts, code, metrics, or content were imported. VentureOS V2 is the quality benchmark, not the visual template. The logo is a local SVG; modest CSS entrance motion respects reduced-motion preferences and mobile uses a static layout.

## Verify locally

From `studenthub-complete`, run `npm ci`, `npm run build`, `npx --no-install tsc --noEmit`; run `npm run start -- --hostname 127.0.0.1 --port 43129`. In another terminal run `node tests/smoke.mjs` and `python -m pip install playwright==1.62.0 && python -m playwright install chromium && python tests/browser_smoke.py`. Set CHROMIUM_EXECUTABLE for an installed system Chromium. The browser test covers clean desktop, mobile/reduced-motion and desktop/reduced-motion contexts, keyboard skip navigation, all three public routes, filtering, empty/reset, horizontal overflow, external requests and page errors. Browser screenshots default to a temporary directory.

The review branch is stacked on original reviewer backend/containment PR #2. This UI is a fictional reviewer interface only, not authenticated, live academic software. No public deployment or real data access is implied by local/CI test evidence.

Local verification: production Next.js build, TypeScript, all three HTTP smoke cases, real Chromium desktop/mobile/reduced-motion browser flows passed with synthetic examples and no external requests.

The CI runner uses the independently installed, pinned @sparticuz/chromium 158.0.1 and Playwright 1.62.0 (same validated local combination), leaving application dependencies untouched. Earlier default runner OS rejected the Playwright 1.57.0 browser dependency installer; build and Node/backend checks still ran successfully.
