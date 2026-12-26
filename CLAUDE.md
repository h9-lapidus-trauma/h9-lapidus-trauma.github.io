# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`golgi` (upstream at `h9.gitlab.ki.se/530950/lapidus-trauma/eukaryote/golgi`, one project of the `eukaryote`
subgroup) is the KI trauma research group's web front end: static HTML published on GitHub Pages at ki-ddts.github.io (the user's decision, 2026-12-21: GitLab
Pages is off on KI's GitLab, and Cloudflare Pages, tried the same day, was taken away entirely). It was the
group's Finder package until 2026-12-20, when it stopped being a Python package (the user's decision): nothing
installs it, and the GitLab project carries the topic `not-a-package`, so the app's Packages section doesn't
offer it.

- `index.html`: the landing page, the group's tools; a tool still being tried out
  has a "Proof of concept" badge ("Konceptbevis", amber, `.badge.poc`: none now, the Swedish National Trauma Triage Criteria' taken away at the user's request,
  2026-12-22; Prototype until the
  user's request, 2026-12-22). **Tags are on the start page's cards alone** (the user's decision, 2026-12-22): a
  tool's page has none beside its title (Internal, Developer and Proof of concept were there, as on its card, until
  then).
- **News** on `index.html` (the user's request, 2026-12-23: anything KI posts for any member shows here): the first
  section under the intro, a card a row (the user's request, 2026-12-23, after three and then two beside each other),
  the whole width as Projects and Tools: its picture at the left (245 × 138, 16:9), then its title and KI's lead (two lines each at
  most) and its date; on a phone rows in one card, the picture small (64 × 48), no lead: what KI has published about the group's members, each KI profile's "Public outreach and news", read by the
  page from KI's feed (`news.ki.se/rest/ki-profile-news?uid=UID`, Swedish `nyheter.ki.se`, by the page's language;
  KI allows it from any site; `UID` their KI user's id as their KI page has it, `data-ki-uid` on their People card).
  A story about several shown once; newest first, three, the rest
  behind "Show all N"; its picture (the story page's `og:image`, as KI's own small version, its image style
  `related_article`, ~20 kB; none where there is none; the user's request), a link to the story at KI (a new tab); its text set as text,
  never HTML; only links to news.ki.se or nyheter.ki.se. Hidden while there is none. Kept in the browser (localStorage: the stories per language, each story's picture
  address), drawn at once on a later visit and then refreshed from KI; KI's two news sites preconnected as the page
  opens (the user's report, 2026-12-23: the pictures came slowly). A member's news shows once
  their card has `data-ki-uid`.
- **The start page is pages under one menu** (the user's request, 2026-12-23, to try, after tabs under the intro and then
  one page to scroll through, both the same day), all in `index.html`: the first page has the intro and News (`#home`),
  then a page each for **Projects**, **Grants**, **Tools**, **Publications** and **People** (in that order, the user's, 2026-12-23; `section.part`, its id the
  address's `#projects`, `#tools`, …; its cards in `#panel-NAME`), one shown at a time (`showPage`, by the address, so a
  link opens it and Back returns), named in the window's title. The **menu** (`.site-bar`, sticky): KI's logo, the group's
  name (the page's `h1`), which leads to the first page, and its department under it, as the footer had them (the
  user's request, 2026-12-23: a phone alone still has a footer, on this page, its menu having the links alone, centred), a link to each section, the shown one marked, and the language switch;
  from 1120 px down the links have a row of their own, which alone stays. **Every page has the same menu** (the user's
  "fix" to the consistency review, 2026-12-23): its CSS (from "The menu at the top of every page") and markup are the
  same on each, so change them all together; on a tool's page the name is no `h1` and Tools is the marked link. It is
  `.site-*` because `.bar` and `.menu` are other things there. What sticks or is scrolled to stays below it
  (`scroll-padding-top`, `.level-stack-inner`, `.pending`, the guidelines' `showStep`). **Every section is in the menu always**, one with nothing in it saying "Research
  projects will be listed here" (`.empty-part`; the user's request, 2026-12-23; `showParts`, to be called whenever cards
  come or go). Projects and tools are each the whole width (the user's request, 2026-12-23, after two beside each other); publications by year, the newest first, each
  year a heading and a card of its own, its articles rows in it (the user's request, 2026-12-23); people small cards, three beside each other (four until the user's request, 2026-12-26), two on a phone. The sections' headings are
  `h2`, the cards' `h3`. `openAddress` shows a card or a member's window the address names. The Developer section is in
  Tools. **People**: each a card (`.tool.person`, `data-person` its name) with their initials in a circle (`.avatar`),
  name and role (no institution, the user's request, 2026-12-23), those of each title together (by seniority as far as it says it, `RANKS`; those
  without one last), a line between them, no headings (the user's requests, 2026-12-26); it opens **their window** (the
  guidelines' details window, `#people/NAME` in the address, Back closing it; the user's requests, 2026-12-23): their
  photo or initials, role and KI profile ↗, then their **Projects**, **Grants** and **Publications**, the cards in
  those sections whose `data-people` names them (each its title as a link, its details below; "None yet" where none).
  So an article, grant or project is added once, with its members in `data-people`, and shows in each one's window.
  One at another university has a link to their profile there (`data-profile-en`, `-sv`), initials and no news (the user's request, 2026-12-26).
  One with a KI profile (`data-ki`, its name in KI's addresses) shows its photo in the initials' place, taken from
  ki.se/profile-image/NAME by the visitor's browser each time (no referrer), cropped as on KI's page (its middle, the user's request, 2026-12-26), so a new photo at KI is shown at once
  (the user's request, 2026-12-23, after a copy kept here, cropped by hand); KI's grey placeholder for one without a
  photo (its answer sent on to ki.se/default-profile-image, seen by `fetch`, which KI allows from any site; told apart
  by size, 180 × 180, until a real photo of that size was taken for it, 2026-12-23), a 404 and KI unreachable leave the initials. Without JavaScript a card goes to
  the KI profile. **Projects**: each a `div.tool.project`, its id `project-NAME` (`#projects/NAME` opens **its window**,
  `showProject`, a person's window's dialog: what the card says, then its grants, people and tools; a press anywhere on the card
  does too; the user's request, 2026-12-26), `data-people` its members. A grant names the project it funds (`data-project`), and the page adds a line to each:
  the grant's the project's title alone (no "Project:", the user's request), a link to the project, and the project's their total alone
  (no "Funding:", the user's request, 2026-12-26; the grants' `data-amount` added up per currency, `data-currency`, "400 000 SEK",
  "400 000 kr", the user's request, 2026-12-23), its grants in its window alone, each a link to its place (`grant-N`, `#grants/N`, briefly outlined). A grant is a `div.tool.grant` with its amount as title, its funder below (the user's request, 2026-12-26, after the funder as title), in the windows' lists too, and its holders; the page has them by year, the newest first, each year a heading over its cards, as the publications' (the user's request, the same day), so a card has no year but in the windows' lists (`data-year`). Its funder's logo, where there is one, at the card's left in a box 44 px high (`.funder`), kept in `funders/` (the user's
  request, 2026-12-23; never loaded from the funder's site). Laerdal Foundation's logo is there (sent by the user, its circle alone, the words cut away, the user's request), Carnegiestiftelsen's (from its own site) and Löf's (put on a white circle), the user's requests, 2026-12-26; a grant's holders
  as their People pictures (photo or initials) at the card's right, where a tool's Open is, the main applicant first,
  no names (each named on hover and to a screen reader), each opening their window over the page, its place and address left as they are (`.holders`, `data-holder`; the
  user's requests, 2026-12-23, after "Main applicant: …" and their names in a line); co-applicants after the main
  applicant, the same size (40 px; smaller, 30 px, until the user's request, 2026-12-23), each a member of the group in People. People are listed only with their consent, the
  site being public, those to be first, then by surname.
- **Publications** on `index.html` (the user's request, 2026-12-23): its section, each article a row linking to its full text at the publisher's (a new
  tab), newest first: its title (the article's own, English in both languages), its year, its authors and journal as
  Vancouver writes them but for the full stops (the user's request, 2026-12-26), and "Full text →" ("Fulltext →"), its link made from its DOI. **Articles**, **PhD theses** ("Avhandlingar"; the user's request, 2026-12-26) or **Master's theses**, one shown
  at a time, chosen in a switch above them (`#pubSwitch`, the criteria pages' `.age-switch`, with their counts; articles to begin with; there only
  when there are two kinds or more, each kind only with something in it), each by year (the user's requests, 2026-12-26, after a section each that folded); a thesis has its university in the journal's place, a link only with a DOI. Both from the group's Zotero library, by the tags `ddts-publication`, `ddts-phdthesis` and
  `ddts-masterthesis` there (the user's decisions, 2026-12-25; nucleus's `_ZOTERO_PROGRAM`). (An article's text as a
  page of ours, its PDF on a page of its own and in a window over the start page were each tried and taken away the
  same day, the user's decision: the publisher's page alone. Its licence, CC BY-NC-ND 4.0, would allow sharing it
  unchanged.)
- **The group's content** (the user's decisions, 2026-12-23: from the group's server rather than written here, published
  by the server itself; started anew the same day, the cards written by hand taken away): the People, Projects, Grants and
  Publications cards are drawn from `https://ki-ddts.github.io/content/research.json`, in a public GitHub repository of its
  own (`ki-ddts/content`) which the group's server writes within minutes of a switch in the app (Team ▸ People, Research ▸
  Projects, a grant's window in Economy) or a tag in Zotero (publications); nucleus's `server/_website.py`. **Never edited by hand**, and
  nothing of it is in this repository. It holds `people` (name in the address, title their name, role { en, sv }, ki, ki_sv, uid),
  `projects` (name in the address, title and summary { en, sv }, status, members), `grants` (funder, year, holders,
  the main applicant first, amount in SEK, project) and `publications` (kind: article, dissertation (a PhD thesis) or thesis (a master's), title, authors, journal, year, doi, members);
  someone with no card under People is still named on their projects and grants (the user's decision, 2026-12-26), without a link; what is public is decided on the server (by default since 2026-12-23, the user's decision, an admin's choice winning); and `tools` (id, name and description { en, sv }, badge, project),
  the published tools' cards (`data-tool`, drawn by `drawTools`: words, badge, order, which are shown; the user's decision,
  2026-12-23, managed in the app's Research ▸ Tools), a project's card listing its tools shown. The cards written in
  `index.html` are what is shown while there is no content; a tool's page and address are always this repository's, and
  a developer tool is never shown by the content. A tool added or released: its card here and nucleus's `TOOLS`
  together. `index.html` reads it as **data, never as a script**, and sets it as text
  alone, so whoever got hold of the server's key could change those texts, never the site's pages or tools: keep it so.
  The start page's script waits for it (four seconds at most, then the last seen, kept in localStorage as
  `group-content`, else none), so it runs in an async function; the page's own texts are put in their language before.
  `drawResearch` then draws the cards, so what is said above of `data-person`, `data-people`, `data-project` and the rest
  is what that gives them. A holder or member is matched to their People card by the name on it; a funder's logo by its
  name in `FUNDER_LOGOS` (index.html), its file in `funders/`. Without content those four sections say so; without JavaScript the intro and the tools alone. The app's Preview shows the same published content,
  or, with its **Simulate content** switch on, made-up content and news from the app (`window.groupContentSimulated`, read
  only where `window.groupPreview` is set, nothing kept in the browser; the user's request, 2026-12-23).
- `server.js`: the group's server for the tools that run on it (`GROUP_SERVER.address`, empty until the server
  serves them, its check and wait; `groupServerReachable`, `groupServerURL`), the one place its address is. A tool
  on the server is marked in `index.html` with `class="tool server"` and `data-server-page` (where on the server):
  hidden, then shown as any card, its "Internal" badge ("Intern") in sky blue (`--network`, #075985 on #E0F2FE; KI's plum and indigo too like the
  Developer badge's magenta, teal read as green, slate grey: the user's reports, 2026-12-22), its Open button the others' blue,
  linking straight to the server once it answers; never shown otherwise (the user's request, 2026-12-21). Its `href` is its fallback page.
  **Report** (the TTA decision with a patient ID, on `classifier.html`; on `snttc.html` too until the user's
  request, 2026-12-23, which took it and the Unfinished cases off that page entirely, New case staying in Next's place
  on its final page) likewise: shown only
  while the server answers (`reportAvailable`), and with it the Unfinished cases (cases not yet reported); New case
  always. Sent to the server's `/decision` (`groupServerURL`), still only pretended while their `demo` is on: then Report is shown in the
  app's preview alone (`GROUP_SERVER.simulated`), never on the published page, where a patient ID would go nowhere.
  **Simulating the hospital network** is the app's alone: Packages ▸ Release ▸ golgi's Preview serves this folder's
  site to the default browser from the app (127.0.0.1 alone), every page with a Simulate hospital network switch put
  in, which sets `window.groupServerSimulated` before the page's scripts run (`server.js`'s `GROUP_SERVER.simulated`):
  the server counts as answering, so its tools show (opening their demo, `data-demo-page`, `groupToolURL`;
  `triage.html` its `DEMO`) and Report with them. The published site has no switch (the user's decisions,
  2026-12-21, after a switch on the site, a public `?simulate` and a choice made in the app before opening).
- `triage.html`: AI-based Triage's fallback: asks the server and sends the visitor on, or says the tool is "Only
  available on the hospital network" (Try again, Open anyway; the user's request, 2026-12-21; the server side is a plan in
  the workspace's IDEAS.md, AI-based triage served by the server).
- `classifier.html`: the AI-based Triage tool itself, in demo mode here (`CONFIG.demo`); the server is to serve it. Anyone
  who knows its address can open it, so while in demo mode it says that the models and their numbers are simulated
  (`disclaimerDemo`, always in view), and it is `noindex`.
- **Developer tools** (the user's decision, 2026-12-22): never published, seen in the app's preview alone. Their pages
  are `NAME.dev.html`, which `.gitignore` leaves out (`*.dev.html`), so they are never committed nor mirrored to
  GitHub (nor kept on GitLab: this Mac's folder is their only copy); their cards on `index.html` are in a
  section of their own below the published tools, **Developer** ("Utvecklare", magenta, open, with its count; the
  published ones under no heading, Published taken away the same day), which carries `data-developer` and `hidden`,
  shown only where `window.groupPreview` is true, which the app's preview sets, so the published site has the
  published tools alone (the user's requests, 2026-12-22). A developer tool's card keeps its magenta "Developer" badge
  (`.badge.developer`). Made public by renaming the page without `.dev`, moving its card up into the published list,
  and its badge as it should be then.
- `sttc.html`: **Stockholm Trauma Transport Criteria** ("Traumastyrning, Region Stockholm"; the user's decision
  on the name, 2026-12-25: they are the region's criteria, not national), a public tool with a permanent address (the user's
  request, the same day; `sttc.html` their choice, after `stockholm-transport.html`, never released; a developer tool, `transport.dev.html`, for some hours, never released). Made from `snttc.html`, its
  counterpart, so **a change to one's picker, checklist, windows or PDF is made in the other too**; without what
  its criteria don't have: Level 2, an age for children, the clarifications' box. Any criterion → the trauma centre, else the nearest
  emergency hospital; `directions`: what the version says to do then, in the result's ⓘ and, in the PDF, under the box that leads there, without headings (the nearest hospital's, which has no box, last), lists as the cautions', which always begin a new page (the user's requests, 2026-12-25); what the
  guidelines say for every patient (multiple casualties, major incidents) is left out (the user's decision, 2026-12-25). Its versions: **2025** (version
  2025_01, from 2025-10-02, in force on 2026-12-25; mechanisms of injury and children's criteria too, and its cautions give a third
  result, Call the trauma surgeon on call), 2021 (from
  2021-06-01), 2019 (2019-10-01, the same criteria word for word), 2017 (2017-06-01, no cautions), 2015 (2015-02-01, 2017's without its
  bleeding, burn and inhalation injury; the ambulance guidelines of 2015, in the Internet Archive) and 2007 (2007-07-01, the first; as
  printed in Läkartidningen 2013;110(7):346, whose Swedish it has, and in English by Rubenson Wahlin 2016), each read from its own
  flowchart, the English the group's. 2007's mechanisms lead to a call, not the trauma centre (`mechanismCalls`, ticks of level "2"), and
  its `strings` have its own results. Mechanism of injury has a page of its own, after the red cards' (the user's decision, 2026-12-25, after a try on the same page). 2025's text over the mechanisms ("A Level 2 trauma team activation…") is its criterion 30's ⓘ, "Unprotected patient
  exposed to high-energy trauma", not in the PDF; on both pages the cautions' `obsNote` is a comment above the card, never in it, and in the PDFs under their box; the pill `notAlarm` ("Not … criteria") is beside Cautions on the card, in the result's window and in the PDFs (the user's requests, 2026-12-25). The PDF's red and
  yellow boxes are both headed Trauma centre transport (2007's yellow one Direct contact before transport), the groups under it as in
  `snttc.html`'s (the user's decision, 2026-12-25, after a box for each group). No interpretation yet. Known but not found: 2012 (its PDF isn't in the Internet Archive), 2014-02-01 and 2023-11-09. The region's own page
  (prehospitalt-kunskapsstod.infosynk.se) is an app no program can read: the user sends pictures of it.
- `mortality.dev.html`: the Mortality Predictor (a developer tool since 2026-12-22, `mortality.html` released once
  before that; the user's request, 2026-12-22): the patient's values
  (age, mechanism, GCS, systolic blood pressure, respiratory rate, heart rate, ISS) in, each score worked out in the
  page as they are typed (nothing sent): **RTS** (Champion 1989, its score) and **TRISS** (Boyd 1987, the MTOS
  coefficients of Champion 1990; probability of death; under 15 the blunt ones), both real, and two proofs of concept,
  Physiology model and AI model, whose formulas are made up and say so (a dashed card, a Proof of concept badge). Each says
  which values it still needs. RTS alone has no probability here: TRISS is the published way to one.
- **A public page's address is permanent from its first release** (the user's request, 2026-12-25): a developer tool made public
  (`NAME.dev.html` renamed `NAME.html`) is never renamed or removed again, so settle its name with the user first.
  `tests/test_permanent.py` stops the release otherwise; what the page says may change.
- **Permanent addresses** (the user's request, 2026-12-25): one printed in a publication can never change. It is marked in its
  page's `<head>`, `<meta name="permanent-address" content="snttc.html?build=…&amp;interpretation=…">`, **when the user says it is
  frozen, never before** (their decision, 2026-12-25). From then on never take the line away, rename or remove the page, renumber,
  or change what that build and interpretation say, not even a typo: a correction is a new one of either.
  `tests/test_permanent.py` compares with what was last released, and the release publishes nothing while it fails. What
  no test sees: the site's own name, ki-ddts.github.io (the GitHub organisation's and its repository's names), which must
  stay too. Marked: none yet. The 2024 criteria, `build=311ab5c`,
  with `interpretation=ba6fede` were for some hours, so they are in the test's `GIVEN_UP`: take them out of it when marking them.
  A marked build freezes `ENGLISH_STRINGS` and `childNote`, which every build shares, as well (a new build has `strings` of its own).
- **Criteria and interpretations have numbers of their own** (the user's decision, 2026-12-25, after a build being both for some
  hours): a **build** is a version of Löf's criteria (`GUIDELINE_VERSIONS`), seldom changed; an **interpretation** the group's
  reading of them, the ⓘ notes and general comments (`INTERPRETATIONS`, newest first, `interpretationAsked`,
  `criterionAbout`), which may change from study to study. "Interpretation" ("Tolkning") on the page, in the PDF and in the address; "Notes" tried and taken back (the user's decision, 2026-12-25). Each is of one build alone (`INTERPRETED`, `interpretationsOf`): ba6fede of 2024's
  (the user's decision, the same day), so 2017 and 2026 have none yet: "None yet" in the box, no ⓘ but where the version
  itself has words (2026's 20, Löf's), the intro the same for all (its sentence on explanations left out for some hours; the user's decisions, the same day), no Full version to download, so Download downloads at once, with no menu (the user's request, 2026-12-25). A new one is written at the top, with its build in `INTERPRETED`,
  `from` another, with only the `notes` that differ. Chosen in the version's box (`#versionMenu`, `versionColumns`: one button, "2024" (the interpretation's number on it tried and taken off, the user's decision, 2026-12-25), a
  column each; the user's request, 2026-12-25, after a row in the ⓘs' window and a picker of its own the same day), for every ⓘ and Download's Full version, whose PDF names it, "Interpretation ID: ba6fede" (its menu row and file name don't: the user's requests, the same day);
  `?build=` and `?interpretation=` in the address
  once chosen, the newest's too, so a copied link always opens the same (`shownToAddress`; the user's request, 2026-12-25). Both numbers are seven characters, as the variable definitions' builds (the user's request, 2026-12-25, after
  "Build 3"; an interpretation's year and count, "2026.1", tried and taken back the same day, too like the guidelines'
  year): the first of the SHA-1 of the text as first written, never made anew.
- Other guidelines get a page each, named after them (the user's request, 2026-12-25; `guidelines.html`, `snttc.html`'s address before,
  taken away the same day, as no old link has to work: the user's decision).
- `snttc.html`: Swedish National Trauma Triage Criteria ("Nationella traumalarmskriterier"), a checklist of them (Säker Traumavård, Löf). **One name everywhere** (the user's decision, 2026-12-25, as in the group's manuscript and Holmberg's studies): that is the criteria's name in English, SNTTC its abbreviation, given in the page's introduction and not in titles (the user's request, the same day), "TTA criteria" the general description, "Nationella traumalarmskriterier" the Swedish; never "Trauma Triage Guidelines", "Trauma Team Activation Criteria" as a name, or SNTTAC. The tool's card has the same name (index.html, cytoplasm's website.swift, nucleus's `_TOOLS_PROGRAM`). **Löf's brochures** are
  neither hosted nor linked to (the user's decision, 2026-12-23; copies of ours, then links to Löf's and the Internet
  Archive's, tried before and never released): the reference alone names them. The references are written as Vancouver's: "Säker Traumavård. Nationella
  traumalarmskriterier: uppdatering 2024. Löf …; 2024." (title and subtitle joined by a colon).
  Every count of criteria is written as a count times one criterion, "2 × anatomical criterion fulfilled", "1 ×
  kriterium för nivå 1 uppfyllt"; with both levels ticked, a line each, their counts padded so Level starts at one
  place (`evenCounts`; the user's requests, 2026-12-22). The age
  switch's Geriatric and Child have their ages as a smaller line below, without brackets (`.age`; the user's
  request, 2026-12-22). Geriatric is shown only for a version with geriatric criteria (`geriatric` in
  `GUIDELINE_VERSIONS`): none of 2017, 2024 and 2026 has any, so it is hidden, the switch Adult and Child alone (a 2028 with
  them listed ahead, 2026-12-22, taken away as it doesn't exist, the user's request, 2026-12-23) (the
  user's request, 2026-12-22; before, a note in the checklist's place saying there were none). Its checklist is to be
  built with the first version that has them.
  A criterion's text can't be selected (`user-select: none`), so clicking its row quickly twice ticks and unticks it
  and never selects a word (the user's request, 2026-12-23). Its tick box is level with its first line when it wraps.
  **Each criterion has an ⓘ** at its row's right end, inside the row's wash (`.crit-row`: the tick box and text, its
  label, and the ⓘ; the result box's `button.info-btn` as it is; the user's requests, 2026-12-22, the ⓘ beside the
  wash, outside it, tried first). It opens the details window, its title the criterion's number (the PDF's,
  `criterionPlace`; a caution has none) with a tag, "Level 1 TTA", "Level 2 TTA" or "Caution", and the criterion smaller on a line below (the user's request, 2026-12-25), and what counts as fulfilling
  it, the item's `about` ({ en, sv }), below (its text unfolded under the row instead tried and taken back, the
  user's requests, 2026-12-22 and 23). The texts are in `INTERPRETATIONS`, by the criterion's number, for every version:
  the group's rules for its reviews, from its study's supplement, in the present and translated (the user's decision, 2026-12-25);
  the unprotected patient's begins with Löf's words and examples (its own `about`). 2–4 (the supplement has only the
  study's method there), the children's and the cautions have none, and no ⓘ (`drawInfos`; the user's decision, 2026-12-25, after an ⓘ saying it hasn't been written). No small text under a criterion any more (2026-12-25). Where there is a pointer the ⓘ is seen only while its row is hovered or the keyboard on
  it (`:focus-visible`, so a click's focus doesn't keep it); always on a touch screen; its room kept
  (the user's request, 2026-12-22).
  **Download** ("Ladda ner"; "Download the criteria (PDF)", then "Download (PDF)", until the user's requests, 2026-12-22), a plain `button.model-btn` with a download arrow, no outline (the word its tooltip) last in the row under the intro, after the version and
  interpretation (`.pickers`; the user's request, 2026-12-25, after the far right of the ← Tools row; it opens a menu, `#pdfMenu`, classifier.html's model menu: Criteria only, then Full version ("Endast kriterier",
  "Fullständig version"; "With notes", "Without notes" first), the former leaving out the `about` texts' page, the user's request, 2026-12-25; the user's request, 2026-12-25; at the page's end until then; in the picker's list and beside the picker tried the same day; none for a placeholder version; the user's request, 2026-12-22: a file downloaded,
  over the print dialog): every criterion of the version shown, in the page's language, by level (each heading
  on the page's own wash for it: Level 1 red, Level 2 yellow, Observandum blue with its note, the text dark in all three, as the page's own level tags; the user's requests, 2026-12-25), each group's criteria numbered 1, 2, … through both levels,
  the number in bold, centred in its column, without a full stop; **the level is shown by a frame in its colour round all its criteria**, a line under its heading too, but none round the notes, every text dark (`frame`, `closeFrame`; coloured numbers, numbers in coloured squares and an edge at the left alone tried and taken back, 2026-12-25; the user's request, 2026-12-23, numbering as in the group's
  supplements, after bullets; the cautions have dashes in the numbers' column, bullets until 2026-12-25), a child's beginning "Barn:" (with its age where it has one, "Barn (1–5 år): Puls …"; on the page, where Child is chosen, "1–5 år: Puls …") and a step in under
  the adults' it belongs to, as on Löf's poster, the numbers all in one column (a child's has
  none, `sameNumber`: **the numbers are exactly those the group's reviewers use**, 1–20 in ribosome's `tta_criteria_mapping`,
  the user's decision, 2026-12-25; ribosome's tests compare the two; never renumber one alone, the reviews made are by
  these numbers), an adults' as it is, without "(Vuxen)" since 2026-12-25, the groups'
  headings in line with the criteria's text, not the numbers (the user's request, 2026-12-25),
  the reference; last, on a page of their own, the `about` texts, each under its criterion (`aboutTitle`, `aboutNote`), after
  the general comments (`generalComments`, in the PDF alone; the
  user's request, 2026-12-25, after the group's supplement), only those written; each page's foot page n / m, the last
  page's the version's address too, centred, that once (no date; the user's requests, 2026-12-25); A4, "2024 version" ("2024 års version") under its title (the user's request, 2026-12-25), named "TITLE (YEAR).pdf". Written by the page itself
  (`downloadGuidelinesPdf`, `pdfFile`), no library: in DM Sans, embedded (the user's request, 2026-12-25),
  from `fonts/DMSans-pdf-Regular.ttf` and `-Bold.ttf`, fetched at the first download (`loadPdfFonts`; PDF's built-in
  Helvetica and Symbol if that fails), kerned by `pdfShow`; ≤ and ≥ at free codes, any other character outside WinAnsi
  becomes "?". Checked by rendering it with PDFKit.
  **The versions' English follows Löf's poster** (the user's texts, 2026-12-25; not the Swedish): the words the poster
  underlines (`underline`, `criterionNodes`, every place they stand), `ENGLISH_STRINGS` (title, level headings,
  cautions' text, before the page's own: `t`). Above the reference, page and PDF, both languages, one note alone: what a child is
  (`definitionsTitle`, "Definitions", "Notes" before, the user's decision, 2026-12-25; `childNote`; translation notes, on the systolic and the seatbelt, removed: the user's decision, 2026-12-25).
  **Additions/clarifications** (`clarifications`, 2024 and 2026; the user's request, 2026-12-25: the English the user's text, the Swedish as in Löf's brochures): Löf's
  own text on criterion 20, not the group's reading, so never left out with the notes: a card under
  Level 2's criteria (`clarificationsCard`) with its criterion alone, the text in that one's ⓘ before the group's note (`clarificationSaid`; the user's request, 2026-12-25), and in the PDF, with or without notes, a box on page 2 before the
  cautions (`clarify`), both in Level 2's yellow (black first), their title without the level ("Level 2 TTA – " before it for a while), the examples with dots in both (the user's requests, 2026-12-25). **Criterion 20 is in it alone, not in Level 2's list** (`clarified: true`, `inBox`; the user's
  request, 2026-12-25), its tick box too: still a Level 2 criterion, number 20, in `level2`'s items as before. Much the same text begins 20's `about` (without "A Level 2 trauma team activation is triggered", the box's opening as Löf's,
  the user's decision, 2026-12-25): look at both when one changes.
  Burns are "≥18% TBSA" (total body surface area) in every version's English, a clarification of ours (the user's request, 2026-12-25);
  the Swedish is Löf's own "≥18 %".
  2017 and 2026 are 2024's but for: 2017 has no unprotected patient (20); 2026's burns have high voltage >1 kV, and its 20 has
  35 km/h as a guide value and e-scooters (18 says "or equivalent, see Additions/clarifications" ("motsvarande, se tillägg/förtydliganden"), the poster's words, after asterisks on 18 and 20, for the poster's "se tillägg/förtydliganden", 2026 alone: the user's request, 2026-12-25).
  **Criterion 18 (motorcycle; 22 until the numbers were merged) is for adults and children** in every version and language (the user's decision, 2026-12-25;
  adults' alone before).
  **Versions** (the user's request, 2026-12-22: a version history like the variable definitions' builds, but published
  by the group itself): `GUIDELINE_VERSIONS`, written by hand in the page, newest first, each its `build`, its
  `year` (2017, 2024, 2026), its `date`, its source and its criteria; a version is added at the top and released, never changed once published. On a
  row of its own under the intro, about a blank line (24 px) below (4 px until the user's request, 2026-12-23), at its right end (at the intro's row's right end, then under it at
  the left, until the user's requests, 2026-12-22; the intro saying where the criteria come from (Säker Traumavård and Löf), that the English translation is the
  group's, and that what counts as fulfilling each criterion (ⓘ) is based on Löf's guidelines and the group's own
  judgement (the user's request, 2026-12-23; the Swedish without the translation's sentence)),
  the version picker looks as the builds' on `registry.dev.html` (its values): one button for the version and the
  interpretation, "2024", opening a box (`.versions`) with a column for each (`versionColumns`; the
  user's request, 2026-12-25) under a field that searches both, "2024 ba6" (`searchVersions`; the user's request, the same day),
  newest first, the shown one
  tinted; choosing in one leaves the box open for the other. A version is its year alone, on the button, in the box and on the
  PDF, the newest's too (the user's requests, 2026-12-22 and 25: the year says which criteria are ticked against and stays true in
  a screenshot), with its build while another has the same year (`versionYear`). Each version's `date`, kept for the record and not
  shown, is the month it was published, YYYY-MM, as
  far as Löf's material shows (2026-11, 2024-10, 2016-12, each source in a comment, the user to confirm each; the user's request, 2026-12-22). (The model picker's menu with "Version 2024" on its button, a line saying what each is, the year as
  the sentence's last word and the Latest tag on the button were each tried the same day.) Choosing another starts
  over as another age group does; `?build=311ab5c` opens one (`versionAsked`; the user's request, 2026-12-25;
  `?version=2024` and `?version=v2` before it taken away the same day, the user's decision; the one it opens on has none). (The report sent
  `guidelineVersion`, and an unfinished case remembered its version, until both were taken off the page, 2026-12-23.) v3 (2026), v2 (2024) and v1 (2017) are listed (the user's
  requests, 2026-12-22), each with its criteria (2026 and 2017 from Löf's brochures, in 2024's wording, the user's
  requests, 2026-12-23; a 2028 listed ahead taken away, 2026-12-23, as it doesn't exist). A version without criteria
  (no `level1`) would be a placeholder showing "This version's criteria haven't been added yet" in the checklist's
  place (a `.version-note`). The page opens on the newest with criteria (`OPENING_VERSION`, none in the address): 2026 since its criteria were written in, 2026-12-23.
- **Variable definitions** (the user's request, 2026-12-22; a developer tool, the user's decision the same day, so its
  pages and `variables/` are ignored by git, never committed nor published, until made public): how the group defines
  and calculates the variables it uses from each registry. Its card in the start page's Developer section opens
  `variables.dev.html` (a card per registry, its abbreviation apart, without brackets, a small grey tag right after the name (at the title's right end too far away), the user's request, 2026-12-22; the Developer badge on the start page's card alone), which opens `registry.dev.html?name=NAME`: the registry's variables, searched by name, description, codes and what they are
  calculated from, one origin at a time, a capsule of Original and Calculated, Original as the page opens (no All,
  no Clear; the count of those shown centred under it; while searching, each side's matches a badge on its top-right corner, white on the accent, none where none match (the user's choice, 2026-12-22; counts inside the capsule, and their room kept, tried and taken back), the search one width of its own, 21 rem (22 too little room for the build's button, which moved the search), the row wrapping on a phone alone, and with nothing listed a card in the list's place, the line under the capsule empty ("No variables match", "No variables match in Original" when the other side has some, "No differences" while comparing) (first said under the capsule, out of place; a button "Show 2 in Calculated" taken away), the user's requests, 2026-12-22; a Filter menu of tags by origin, scale and type tried and taken
  back; the user's decisions, 2026-12-22); each with its origin (the user's requests, 2026-12-22): **Original** (the
  registry's own) or **Calculated** (ours, from other variables alone), said by the capsule (no badge of
  its own; the scale only in its card), and the original ones our code changes **Modified** too (its calculation names
  itself among what it is calculated from: an amber badge, their row's one; Original and Modified merged in the capsule) and a sentence in its card, each a card unfolding its type, scale, order, unknown and inapplicable
  codes, codes and meanings, what it is calculated from (each a link to that variable, `#var-NAME`), its calculation
  as ribosome's code and the registry's own functions that code calls (each block as an editor shows a file: a header
  with Python's logo, the PSF's mark as its trademark policy allows, from JupyterLab's paths, and its name; coloured by the page's own small tokenizer, `python()`: keywords, strings, numbers, comments; the user's request,
  2026-12-22). `variables/index.json` lists the registries
  to be published, written by hand (`{"registries": [{"name", "title": {"en", "sv"}, "about": {"en", "sv"}}]}`; SweTrau
  and TRK, an empty template in ribosome so far, the user's request, 2026-12-22); `variables/NAME/` is made, never written by hand: GRP Lapidus Trauma's Release and Preview run
  cytoplasm's `website-variables.py` first, from ribosome as released (GitLab's `main` as that Mac last fetched it):
  every released build on record, a frozen copy for each version and its definitions (`VERSION.json`, never
  rewritten) and their list (`index.json`, newest first, each with every build that had it). **Builds** (the user's requests, 2026-12-22: a study cites the build it ran with, which `data.load` prints): the page shows the latest; a button at the search row's right end
  says the build shown (**Latest**, "Senaste", for the newest; both builds when two are compared, "0449959 ↔ Latest")
  and opens **one build field** ("Search", "Sök", as the guidelines' versions; "Specify a build" until
  2026-12-22) in a box under it, its right edge the button's (closed by a click elsewhere, Escape,
  or choosing a build; the user's request, 2026-12-22: a row of its own above the search, a label before the field,
  a second field behind its own Compare, Version history opening the field above the search, the search hidden until
  a build is chosen and the latest always a pill were each tried and taken back the same day); typing narrows a list
  of the builds on record (newest first, each with its day alone, choosing the newest showing whichever is newest; a latest tag, and Latest as a row of its own above Earlier versions, tried and taken back, the user's requests, 2026-12-22; the one shown tinted, its build in the accent; the button and box as `classifier.html`'s model picker: unframed, a grey wash, a chevron turned while open: the user's question, 2026-12-22; the box as wide as its rows, the room after a day the room before its build, its rows spaced as the model menu's, 6 px from the edge, 9 by 12 px inside, 6 px apart, its width the whole list's as it opens, kept while typing narrows it: the user's requests the same day), chosen by a click or
  Return, never by typing alone, and shown alone. **⌘-click** (Ctrl elsewhere) a build in the list compares it with the one shown, the
  active one, always (both violet alike in the list; either ⌘-clicked while comparing unselected, the other shown alone,
  the box staying open; the user's requests, 2026-12-22, after the one ⌘-clicked compared with the one shown, then any
  two ⌘-clicked compared, then back), said by a faint line at the box's bottom ("⌘-click build to compare", "⌘-klicka på bygge för att jämföra", Ctrl+ elsewhere; the user's wording, 2026-12-22; a ⇄ on each
  row while hovered tried and taken back, as it needed room the box, as wide as its rows, hasn't), tinted violet there (Changed's), the button naming both; ⌘-click it again to stop (the user's request,
  2026-12-22; a Compare on each row, and Compare with… as the box's last row, tried and taken away the same day;
  `?compare=` opens one too). No pills in the field
  (the user's report, 2026-12-22: pills made it look as if a second build were expected, when mostly one past version
  is browsed; pills, Backspace taking them away and a second pill to compare were tried the same day); what is wrong
  with what is typed said in the box under the list. `?build=`
  (or `?version=`) and `?compare=` open them. **Comparing** (the user's request, 2026-12-22): the list holds only
  the variables that differ, from the older build to the newer whichever field holds which (`compared()`): New,
  Removed or Changed badges; a changed one's card opens with what changed (each part crossed out in red then green,
  codes one by one, its calculation and the registry's functions it calls line by line, `lines()`), then its newer
  definition; codes in another order are no change; a function compared only where both builds recorded it (ribosome before
  0.3.4 recorded none; website-variables.py writes `helpers` only when ribosome gives them); "No differences" when the two define them alike. (A version
  menu, the build and day, a Copy link, a note for an earlier version and a line of counts under the title were each
  tried and taken away the same day.) A registry is added by a line in `index.json`, after checking its definitions
  hold nothing that isn't to be public (TriageAkuten's variables name its reviewers, so it isn't listed). Made public as any
  developer tool (above), and `variables/` taken out of `.gitignore`, with the links between its two pages.
- `icon.png` (180 px), `favicon.ico` (16, 32, 48 px; asked for by browsers by themselves) and `icon-touch.png` (a phone's home screen, on white), all drawn from `icon.svg`, which no page links: the site's icon in
  the browser's tab, a computer's screen in the site's dark blue, `--accent`, with a red drop of blood on it (the user's idea, 2026-12-25; the drop alone, a white heartbeat line on dark blue, the app's icon simplified, dark and in KI's plum, tried first; not KI's seal: unreadable that small, and KI's to allow), linked in every page's head: a
  new page has the same two links; count their `?v=` up on every page when the icon changes, as browsers keep the old one. Without one Safari shows the address's first character.
- `KI_digital_logotyp_positiv_RGB.svg`: Karolinska Institutet's logo, as KI supplies it.
- `fonts/`: DM Sans (SIL Open Font License, `OFL.txt`), self-hosted so no visitor data goes to Google. The woff2 are the
  pages'; `DMSans-pdf-*.ttf` the PDF's alone: Google Fonts' variable DM Sans made static with fontTools (wght 400 and 700,
  opsz 14) and cut down to WinAnsi with ≤ and ≥, kerning kept and ligatures not (`pdfShow` counts on it).
- **Publishing** (set up by the user, 2026-12-21): GitLab push-mirrors the project (Settings ▸ Repository ▸
  Mirroring repositories, protected branches alone, with a fine-grained GitHub token of a year's validity) to GitHub's
  `ki-ddts/ki-ddts.github.io` (public, SHA-1, in the organisation `ki-ddts`, renamed
  from `h9-lapidus-trauma` by the user, 2026-12-23; the old site address answers no more), which
  GitHub Pages publishes from `main`, the repository's root. No CI: the project has no `.gitlab-ci.yml`. The whole
  repository is public there, its history and notes too, so nothing secret ever goes in.
  `.nojekyll` (empty) keeps GitHub from running Jekyll, which would turn `README.md` and `CLAUDE.md` into pages.
- Every page is self-contained (its CSS and JavaScript inline) but for the group's content (the start page's, above) and `server.js`, which all seven share
  (`index.html`, `triage.html`, `snttc.html`, `classifier.html`, `mortality.dev.html`, `variables.dev.html`,
  `registry.dev.html`); nothing is built (the variable definitions' JSON is made by the app, above). Supplied together on 2026-12-21
  (the user's `frontend` folder), replacing the earlier landing page.

## Conventions

- **A new control copies its counterpart first** (the user's rule, 2026-12-22, after the build menu of
  `registry.dev.html` was made with values of its own and had to be brought in line point by point): before adding a
  menu, button, switch, badge, card or field, find the one the site already has of that kind and take its sizes,
  padding, spacing, corners, shadow, colours, states (hover, open, chosen) and symbols as they are, unless the user
  asks otherwise; say which it copies in a comment. The site's own so far: the menu is `classifier.html`'s model
  picker (`.model-btn`, `.menu`: an unframed button with a grey wash and a turning chevron; the box 12 px corners,
  6 px padding, shadow 0 10px 30px .14; rows 9 by 12 px, 8 px corners, 6 px apart, the chosen one #E4ECF4 with its
  name in the accent); a switch of a few is the capsule (`.choice`, `.age-switch`); a tag is `.badge`. When one
  copy changes, change the others with it.
- **The column is 46 rem wide on every page** (44 until the user's request, 2026-12-22, then 45; 46 tried the same day, then chosen, the user's request, 2026-12-23): `main`'s
  `max-width`, the triage pages' `.layout` column, their details window's width, and the room beside it for the side
  list and result box (`(100vw - 46rem) / 2`), whose wide-screen breakpoint, 1352px (1320, then 1336 before), moves with it.
- **Cards are one height across the site** (the user's request, 2026-12-23): News, projects, grants, tools and
  `variables.dev.html`'s registries 140 px on a computer (`min-height`; News its picture's 138 and its border; 151 tried first), and in every list each
  card as tall as its tallest (`grid-auto-rows: 1fr`), so one with more text makes its whole list taller; on a phone each as tall as what it says, but for People's (the user's request, 2026-12-26).
  People's small cards one height of their own; publications are rows, as tall as their title needs. A new card takes these.
- `VERSION`: its version, raised by the app's Release as the packages' are (the kind of change chosen in its row;
  the user's request, 2026-12-21, from 0.1.1, its last as a package). Public on GitHub as every file here.

- The group's name is Data-Driven Trauma Science, in Swedish Datadriven traumaforskning (the user's decision,
  2026-12-23): written exactly so in every page's menu (`group`), the start page's title and its heading (`h1`).
  DDTS is its short form for addresses alone, never shown on the pages.
- On a phone (520px wide or less): the footer (KI's logo and the group) on the start page alone, no page having one on
  a computer (the user's requests, 2026-12-21 and 2026-12-23); its logo above the group's name (the department's name
  in two even lines, `text-wrap: balance`), and the language
  switch on the start page alone, centred at the very bottom, below the footer (`placeSwitch` moves it there; the
  choice kept for every page, `site-lang`). The menu is its links alone, centred, no name (kept for screen readers);
  the group's name in the footer leads to the first page (the user's requests, 2026-12-21 and 2026-12-26).
- **The back link** at a page's top: "← Tools" ("← Verktyg") to the start page's Tools (← Home until the menu came to every
  page, 2026-12-23), .95rem in the accent, on every page; a page below another ("← Registries"
  on registry.dev.html) goes back to that one. Under it the page's title, 1.8rem as the start page's headings, `main`
  starting 48 px below the menu, 24 on a phone (the user's request, 2026-12-26).
- **A page in a language by its address**: `?lang=sv` or `?lang=en` (`server.js`'s `siteLangFromAddress`) opens any
  page in it and keeps it as the browser's choice; the switch writes the language into the address
  (`siteLangToAddress`, the page not loaded again), so a bookmark keeps it. Without it, the choice kept, else
  English, whatever the browser's language (the user's request, 2026-12-25; the browser's language before).
- **A page never counts on what is new in `server.js`**: GitHub lets browsers keep each file for 10 minutes, apart, so
  for a while after a release a page may run with the old `server.js`. A function added to it is called only after
  `typeof … === "function"` (as `siteLangFromAddress`, `siteLangToAddress`); without that, the whole script stopped
  on a phone and the guidelines page (then Guideline-based Triage) showed no criteria (the user's report, 2026-12-21).
- **Nothing moves as a page loads** (the user's report, 2026-12-22): each page preloads DM Sans (`<link
  rel="preload">`), and one to be shown in Swedish is kept unseen (`lang-pending`, set by a small script in its head
  as `server.js`'s `?lang` or the kept choice decide) until its texts are put in Swedish, at
  most a second. A new page copies both from the others.
- The site's files are kept as they were supplied; don't reformat them. Everything in the repository is served, so
  a file that isn't the site's (notes, other sources) is not kept here.
- Every push to `main` publishes the site, a minute or two after GitLab mirrors it. It is public: who may see it is
  the user's decision alone.
- No patient data, ever: the site is static and may be public.
