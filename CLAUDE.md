# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`golgi` (upstream at `h9.gitlab.ki.se/530950/lapidus-trauma/eukaryote/golgi`, one project of the `eukaryote`
subgroup) is the KI trauma research group's web front end: static HTML published on GitHub Pages at h9-lapidus-trauma.github.io (the user's decision, 2026-12-21: GitLab
Pages is off on KI's GitLab, and Cloudflare Pages, tried the same day, was taken away entirely). It was the
group's Finder package until 2026-12-20, when it stopped being a Python package (the user's decision): nothing
installs it, and the GitLab project carries the topic `not-a-package`, so the app's Packages section doesn't
offer it.

- `index.html`: the landing page, the group's tools (Available, and Coming soon folded, none now); a tool still being tried out
  has a "Proof of concept" badge ("Konceptbevis", amber, `.badge.poc`: Guideline-based Triage; Prototype until the
  user's request, 2026-12-22), beside its page's title too, as
  "Internal" is beside `classifier.html`'s (each page's tags as its card's on the landing page).
- `server.js`: the group's server for the tools that run on it (`GROUP_SERVER.address`, empty until the server
  serves them, its check and wait; `groupServerReachable`, `groupServerURL`), the one place its address is. A tool
  on the server is marked in `index.html` with `class="tool server"` and `data-server-page` (where on the server):
  hidden, then shown as any card, its "Internal" badge ("Intern") in sky blue (`--network`, #075985 on #E0F2FE; KI's plum and indigo too like the
  Developer badge's magenta, teal read as green, slate grey: the user's reports, 2026-12-22), its Open button the others' blue,
  linking straight to the server once it answers; never shown otherwise (the user's request, 2026-12-21). Its `href` is its fallback page.
  **Report** (the TTA decision with a patient ID, on `guidelines.html` and `classifier.html`) likewise: shown only
  while the server answers (`reportAvailable`), and with it the Unfinished cases (cases not yet reported); New case
  always. Sent to the server's `/decision` (`groupServerURL`), still only pretended while their `demo` is on.
  **Simulating the hospital network** is the app's alone: Packages ▸ Release ▸ golgi's Preview serves this folder's
  site to the default browser from the app (127.0.0.1 alone), every page with a Simulate hospital network switch put
  in, which sets `window.groupServerSimulated` before the page's scripts run (`server.js`'s `GROUP_SERVER.simulated`):
  the server counts as answering, so its tools show (opening their demo, `data-demo-page`, `groupToolURL`;
  `triage.html` its `DEMO`) and Report with them. The published site has no switch (the user's decisions,
  2026-12-21, after a switch on the site, a public `?simulate` and a choice made in the app before opening).
- `triage.html`: AI-based Triage's fallback: asks the server and sends the visitor on, or says the tool is "Only
  available on the hospital network" (Try again, Open anyway; the user's request, 2026-12-21; the server side is a plan in
  the workspace's IDEAS.md, AI-based triage served by the server).
- `classifier.html`: the AI-based Triage tool itself, in demo mode here (`CONFIG.demo`); the server is to serve it.
- **Developer tools** (the user's decision, 2026-12-22): never published, seen in the app's preview alone. Their pages
  are `NAME.dev.html`, which `.gitignore` leaves out (`*.dev.html`), so they are never committed nor mirrored to
  GitHub (nor kept on GitLab: this Mac's folder is their only copy); their cards on `index.html` are in a
  section of their own below the published tools, **Developer** ("Utvecklare", magenta, open, with its count; the
  published ones under no heading, Published taken away the same day), which carries `data-developer` and `hidden`,
  shown only where `window.groupPreview` is true, which the app's preview sets, so the published site has the
  published tools alone (the user's requests, 2026-12-22). A developer tool's card keeps its magenta "Developer" badge
  (`.badge.developer`). Made public by renaming the page without `.dev`, moving its card up into the published list,
  and its badge as it should be then.
- `mortality.dev.html`: the Mortality Predictor (a developer tool since 2026-12-22, `mortality.html` released once
  before that; the user's request, 2026-12-22): the patient's values
  (age, mechanism, GCS, systolic blood pressure, respiratory rate, heart rate, ISS) in, each score worked out in the
  page as they are typed (nothing sent): **RTS** (Champion 1989, its score) and **TRISS** (Boyd 1987, the MTOS
  coefficients of Champion 1990; probability of death; under 15 the blunt ones), both real, and two proofs of concept,
  Physiology model and AI model, whose formulas are made up and say so (a dashed card, a Proof of concept badge). Each says
  which values it still needs. RTS alone has no probability here: TRISS is the published way to one.
- `guidelines.html`: Guideline-based Triage, a checklist of the Swedish national trauma team activation criteria (Säker Traumavård, 2024; its source PDF is not kept here).
  Every count of criteria is written as a count times one criterion, "2 × anatomical criterion fulfilled", "1 ×
  kriterium för nivå 1 uppfyllt"; with both levels ticked, a line each, their counts padded so Level starts at one
  place (`evenCounts`; the user's requests, 2026-12-22). `classifier.html`'s Guidelines tab the same.
- **Variable definitions** (the user's request, 2026-12-22; a developer tool, the user's decision the same day, so its
  pages and `variables/` are ignored by git, never committed nor published, until made public): how the group defines
  and calculates the variables it uses from each registry. Its card in the start page's Developer section opens
  `variables.dev.html` (a card per registry), which opens `registry.dev.html?name=NAME`: the registry's variables, searched by name, description, codes and what they are
  calculated from, one origin at a time, a capsule of Original and Calculated, Original as the page opens (no All,
  no Clear; the count of those shown centred under it; a Filter menu of tags by origin, scale and type tried and taken
  back; the user's decisions, 2026-12-22); each with its origin (the user's requests, 2026-12-22): **Original** (the
  registry's own) or **Calculated** (ours, from other variables alone), said by the capsule (no badge of
  its own; the scale only in its card), and the original ones our code changes **Modified** too (its calculation names
  itself among what it is calculated from: an amber badge, their row's one; Original and Modified merged in the capsule) and a sentence in its card, the counts of each under the title; each a card unfolding its type, scale, order, unknown and inapplicable
  codes, codes and meanings, what it is calculated from (each a link to that variable, `#var-NAME`), its calculation
  as ribosome's code and the registry's own functions that code calls (each block as an editor shows a file: a header
  with Python's logo, the PSF's mark as its trademark policy allows, from JupyterLab's paths, and its name; coloured by the page's own small tokenizer, `python()`: keywords, strings, numbers, comments; the user's request,
  2026-12-22). `variables/index.json` lists the registries
  to be published, written by hand (`{"registries": [{"name", "title": {"en", "sv"}, "about": {"en", "sv"}}]}`; SweTrau
  alone so far); `variables/NAME/` is made, never written by hand: GRP Lapidus Trauma's Release and Preview run
  cytoplasm's `website-variables.py` first, from ribosome as released (GitLab's `main` as that Mac last fetched it):
  every released build on record, a frozen copy for each version and its definitions (`VERSION.json`, never
  rewritten) and their list (`index.json`, newest first, each with every build that had it). **Versions and builds**
  (the user's requests, 2026-12-22: a study cites the build it ran with, which `data.load` prints): the page shows the
  latest, or `?version=` or `?build=` (4 to 40 characters of one); the menu beside "Definitions of ribosome" switches
  (a version released twice, Keep version, named with its build), **Find a build** beside it opens the definitions of
  the build typed (a Copy link to this version tried and taken away the same day); the address says which; an earlier
  one has a note with Show the latest. A registry is added by a line in `index.json`, after checking its definitions
  hold nothing that isn't to be public (TriageAkuten's variables name its reviewers, so it isn't listed). Made public as any
  developer tool (above), and `variables/` taken out of `.gitignore`, with the links between its two pages.
- `KI_digital_logotyp_positiv_RGB.svg`: Karolinska Institutet's logo, as KI supplies it.
- `fonts/`: DM Sans (SIL Open Font License), self-hosted so no visitor data goes to Google.
- **Publishing** (set up by the user, 2026-12-21): GitLab push-mirrors the project (Settings ▸ Repository ▸
  Mirroring repositories, protected branches alone, with a fine-grained GitHub token of a year's validity) to GitHub's
  `h9-lapidus-trauma/h9-lapidus-trauma.github.io` (public, SHA-1, in the organisation `h9-lapidus-trauma`), which
  GitHub Pages publishes from `main`, the repository's root. No CI: the project has no `.gitlab-ci.yml`. The whole
  repository is public there, its history and notes too, so nothing secret ever goes in.
  `.nojekyll` (empty) keeps GitHub from running Jekyll, which would turn `README.md` and `CLAUDE.md` into pages.
- Every page is self-contained (its CSS and JavaScript inline) but for `server.js`, which all seven share
  (`index.html`, `triage.html`, `guidelines.html`, `classifier.html`, `mortality.dev.html`, `variables.dev.html`,
  `registry.dev.html`); nothing is built (the variable definitions' JSON is made by the app, above). Supplied together on 2026-12-21
  (the user's `frontend` folder), replacing the earlier landing page.

## Conventions

- `VERSION`: its version, raised by the app's Release as the packages' are (the kind of change chosen in its row;
  the user's request, 2026-12-21, from 0.1.1, its last as a package). Public on GitHub as every file here.

- On a phone (520px wide or less, each page alike): the footer (KI's logo and the group) on the start page alone,
  the others without it (the user's request, 2026-12-21); its logo above the group's name (the department's name
  in two even lines, `text-wrap: balance`), and the language
  switch on the start page alone, its right edge the content's (the choice kept for every page, `site-lang`; the
  user's requests, 2026-12-21).
- **The back link** at a page's top: "← Home" ("← Startsida") to the start page, on every page (triage.html and
  variables.dev.html said All tools until the user's request, 2026-12-22); a page below another ("← Registries"
  on registry.dev.html) goes back to that one.
- **A page in a language by its address**: `?lang=sv` or `?lang=en` (`server.js`'s `siteLangFromAddress`) opens any
  page in it and keeps it as the browser's choice; the switch writes the language into the address
  (`siteLangToAddress`, the page not loaded again), so a bookmark keeps it. Without it, the choice kept, else the
  browser's language (the user's request, 2026-12-21).
- **A page never counts on what is new in `server.js`**: GitHub lets browsers keep each file for 10 minutes, apart, so
  for a while after a release a page may run with the old `server.js`. A function added to it is called only after
  `typeof … === "function"` (as `siteLangFromAddress`, `siteLangToAddress`); without that, the whole script stopped
  on a phone and Guideline-based Triage showed no criteria (the user's report, 2026-12-21).
- **Nothing moves as a page loads** (the user's report, 2026-12-22): each page preloads DM Sans (`<link
  rel="preload">`), and one to be shown in Swedish is kept unseen (`lang-pending`, set by a small script in its head
  as `server.js`'s `?lang`, the kept choice or the browser's language decide) until its texts are put in Swedish, at
  most a second. A new page copies both from the others.
- The site's files are kept as they were supplied; don't reformat them. Everything in the repository is served, so
  a file that isn't the site's (notes, sources such as PDFs) is not kept here.
- Every push to `main` publishes the site, a minute or two after GitLab mirrors it. It is public: who may see it is
  the user's decision alone.
- No patient data, ever: the site is static and may be public.
