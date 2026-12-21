# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`golgi` (upstream at `h9.gitlab.ki.se/530950/lapidus-trauma/eukaryote/golgi`, one project of the `eukaryote`
subgroup) is the KI trauma research group's web front end: static HTML published on Cloudflare Pages (project `h9-lapidus-trauma`, at h9-lapidus-trauma.pages.dev, renamed from ki-lapidus-trauma on 2026-12-21; GitLab Pages
until 2026-12-21, when the user moved it). It was the
group's Finder package until 2026-12-20, when it stopped being a Python package (the user's decision): nothing
installs it, and the GitLab project carries the topic `not-a-package`, so the app's Packages section doesn't
offer it.

- `index.html`: the landing page, the group's tools (Available, and Coming soon folded).
- `classifier.html`: the Trauma Triage tool. `guidelines.html`: Guideline-based Triage, a checklist of the Swedish
  national trauma team activation criteria (Säker Traumavård, 2024; its source PDF is not kept here).
- `KI_digital_logotyp_positiv_RGB.svg`: Karolinska Institutet's logo, as KI supplies it.
- `fonts/`: DM Sans (SIL Open Font License), self-hosted so no visitor data goes to Google.
- `.gitlab-ci.yml`: the `deploy` job (the user's, written on GitLab, 2026-12-21): on `main` alone, copies every
  `.html` and `.svg` and `fonts/` into `public/` and deploys it with Cloudflare's `wrangler` (its token a CI variable
  of the project's, never here).
- GitHub Pages too (the user's, 2026-12-21): GitLab push-mirrors the project to GitHub's
  `h9-lapidus-trauma/h9-lapidus-trauma.github.io` (public), published from `main` at h9-lapidus-trauma.github.io.
  `.nojekyll` (empty) keeps GitHub from running Jekyll, which would turn `README.md` and `CLAUDE.md` into pages.
- Every page is self-contained (its CSS and JavaScript inline); nothing is built. Supplied together on 2026-12-21
  (the user's `frontend` folder), replacing the earlier landing page.

## Conventions

- The site's files are kept as they were supplied; don't reformat them. A new file the site needs that isn't an
  `.html` or `.svg` is added to the `deploy` job's `cp` line too.
- Every push to `main` publishes the site. On Cloudflare Pages it is public: who may see it is the user's decision
  alone.
- No patient data, ever: the site is static and may be public.
