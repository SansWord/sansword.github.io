# sansword.io TODO

Plan for hosting multiple pages under sansword.io with a home page that lists them. Inventory of current pages: [`pages.md`](pages.md).

## Done

- [x] Custom domain `sansword.io` on the user site, verified, HTTPS enforced (2026-12-21)
- [x] Replaced hardcoded `sansword.github.io` URLs with `sansword.io` (#5)
- [x] Moved the wedding site to `sansword_ishin/`, root is a placeholder (#6)
- [x] mastermind served at `sansword.io/mastermind/`, brainless root forwards to `demo/`, HTTPS enforced on all 15 project sites (2026-12-22)
- [x] Moved `nccu_fhl/` to its own repo `nccu_fhl_home_2015` (full 2015-03-22 recording + Q&A transcript, coming-soon page at `sansword.io/nccu_fhl_home_2015/`); gist audio link updated (2026-12-22)
- [x] Step 1 cleanup (#7): Pages deploys via GitHub Actions (`.github/workflows/pages.yml`) excluding `*.md`, `*.py` and `_notes/`; non-page files moved into `files/` (2026-12-22)

## Step 1 follow-up: review `files/`

Everything in `files/` is still public at `sansword.io/files/...`. Decide per item: keep public, move off the site (Drive / private repo / GitHub Release), or delete.

- [ ] `files/backups/` — videos and an archived BBS article (14 MB)
- [ ] `files/cached_page/` — 2 saved Facebook pages (8 MB)
- [ ] `files/print/hk_bookstore.pdf` — added 2026-07 as a bookstore sign; check whether any printed sign or QR code pointed at the old `/print/` URL
- [ ] `files/wkd/` — obituary images; check whether they were shared by URL
- [ ] `files/sansword_cv_2015_blank.pdf` — old CV
- [ ] `files/bronze/`, `files/xxxxcat/`, `files/pdf/`, `files/feedtest/`, `files/carousal/`, `files/seeds.zip`, `files/test.html`, `files/test.weinre.html`
- [ ] Commit `pages.md` and `todo.md` (the workflow keeps `*.md` off sansword.io; still readable on github.com)

## Step 2: `projects.json` — single source for the home page

- [x] Schema: top-level `categories` (display order, en/zh labels), `links` (header: résumé, blog, GitHub, LinkedIn), `projects`. Each project: `id`, `title`, `url` (site-relative), `repo`, `category` (primary, one), `tags` (extra categories for filtering), `year`, `lang`, `desc`, optional `image`, `alt` (other-language versions), `related`, `listed: false` + `note` for deliberate omissions
- [x] Filled from `pages.md`: 38 listed, 8 unlisted (tests, placeholder, duplicate, header links, `files/`)
- [x] Grouping: games, music, civic & politics, tools, interactive explainers, articles, community & talks, products; everything hand-built before mid-2025 goes in an archive section by year
- [x] `sans_blog/` and the résumé are header links; articles are listed directly
- [x] 三巨頭拉罷 kept in both versions on purpose (2024 hand-built `3_politics_roller/`, 2026 AI rebuild) and linked via `related` to show the same project built by human vs AI
- [ ] Review the drafted `desc` text, especially entries whose pages had no description (sans_cube, 33_bld_practice_tool, mastermind, visualize_sort, team_fire_kog, guasi, rag-evaluation, archive items)
- [ ] Pick `featured` items, if any

## Step 3: home page

- [ ] Build root `index.html` that renders `projects.json` (cards, tag/year filter, featured first)
- [ ] Add `og:` / `twitter:` metadata and a canonical URL for `https://sansword.io/`
- [ ] Convention for every project page: `<title>`, description, `og:image`, and a small "← sansword.io" back link
- [ ] Add the back link to existing listed pages (repo sites need a commit in each repo)

## Step 4: later

- [ ] Rule for new projects: own repo if it has ongoing code / a build step / its own README; folder in this repo if it's a one-off page or article; raw files go off-site
- [ ] Move large in-repo projects to their own repos with the same name, so URLs stay the same: `team_fire_kog`, `3_politicians_slot_machine`, `33_bld_practice_tool`
- [ ] Shrink git history (`.git` is ~380 MB vs ~80 MB of current files) with `git filter-repo`; rewrites history and needs a force-push
- [ ] Script or GitHub Action that lists live Pages sites and flags any not in `projects.json`
- [ ] Naming for new repos: lowercase-hyphen, never rename after launch (renames break Pages URLs), never reuse a folder name from this repo
- [ ] Tabled: duplicates `guasi/` vs `guasi-pitch/`, and the shadowed `mastermind/` folder
- [ ] Update the `resume` repo description (still says `sansword.github.io/resume/`)
- [ ] Other repos still use `sansword.github.io` in `og:image`: `no_party_for_wanna`, `puma_heart_island_navigator`, `resume`, `sans_geometry` (works via redirect; switch to `sansword.io`)
- [ ] Decide what to do with `sansword.tw` (Gandi, expires 2027-03-28) now that nothing points to it
