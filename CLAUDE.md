# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`golgi` (upstream at `h9.gitlab.ki.se/530950/lapidus-trauma/eukaryote/golgi`, one project of the `eukaryote`
subgroup) is the KI trauma research group's web front end: static HTML published with GitLab Pages. It was the
group's Finder package until 2026-12-20, when it stopped being a Python package (the user's decision): nothing
installs it, and the GitLab project is to carry the topic `not-a-package`, so the app's Packages section doesn't
offer it.

- `index.html`: the landing page, the group's tools (Available, and Coming soon folded). Its Trauma Triage tool links
  to `classifier.html`, not here yet (the user's decision, 2026-12-20: two files for now), so that link leads nowhere
  until it is added.
- `KI_digital_logotyp_positiv_RGB.svg`: Karolinska Institutet's logo, as KI supplies it.
- `.gitlab-ci.yml`: the `pages` job, which copies those two files into `public/` on the default branch alone.

## Conventions

- The site's files are kept as they were supplied; don't reformat them. A new file the site needs is added to
  the `pages` job's `cp` line too.
- Every push to `main` publishes the site. Who may see it is the project's Pages access setting, the user's decision
  alone.
- No patient data, ever: the site is static and may be public.
