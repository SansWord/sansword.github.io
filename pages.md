# GitHub Pages inventory

Snapshot taken 2026-12-22 (updated after the fixes below). "Updated" is the repo's last push (separate repos) or the folder's last commit (this repo). "Status" is what the live URL returned over HTTPS.

## Issues found

Fixed on 2026-12-22:
- ~~mastermind unreachable~~: removed the `mastermind.sansword.tw` custom domain, so it now serves at https://sansword.io/mastermind/. The repo version takes precedence over this repo's `mastermind/` folder.
- ~~brainless_murder_news_reporter 404 at root~~: added a root `index.html` on `gh-pages` that forwards to `demo/`.
- ~~Project sites don't enforce HTTPS~~: enforcement is on for all 15 project sites; `http://` now 301-redirects to `https://`.

Still open:
1. **Duplicates (tabled):** `guasi/` and `guasi-pitch/` are the same page (`guasi/` adds a PDF). The `mastermind/` folder in this repo duplicates the `mastermind` repo and is unreachable (the repo wins at `/mastermind/`).
2. **Stale text:** the `resume` repo description still says "hosted at https://sansword.github.io/resume/".
3. `sansword.tw` (Gandi, expires 2027-03-28) no longer hosts anything from GitHub Pages.

## 1. Separate repos with Pages (17)

| URL | Repo | Title | Updated | Status | Source |
|---|---|---|---|---|---|
| https://sansword.io/ | `sansword.github.io` | SansWord (placeholder) | 2026-12-22 | 200 | main, legacy |
| https://aitian.dev/ | `aitian` | AI展 (aitian) — AI Demo Meetup | 2026-12-02 | 200 | main, workflow |
| https://sansword.io/no_party_for_wanna/ | `no_party_for_wanna` | 借用凱達格蘭大道大作戰 | 2026-11-30 | 200 | main, workflow |
| https://sansword.io/puma_heart_island_navigator/ | `puma_heart_island_navigator` | 沈伯洋 HEART 政策島 導覽器 | 2026-10-24 | 200 | main, workflow |
| https://sansword.io/resume/ | `resume` | Wen-Kai "SansWord" Huang — Senior Software Engineer | 2026-09-26 | 200 | main, legacy |
| https://sansword.io/sans_bass/ | `sans_bass` | sans_bass — stem player | 2026-09-17 | 200 | gh-pages, legacy |
| https://sansword.io/sans_geometry/ | `sans_geometry` | Heliocentric vs Geocentric Orbit Simulator | 2026-09-11 | 200 | main, legacy |
| https://sansword.io/sans_cube/ | `sans_cube` | SansBlueCube (Bluetooth Rubik's cube) | 2026-05-01 | 200 | main, workflow |
| https://sansword.io/cut_sh/ | `cut_sh` | Building cut.sh with Claude | 2026-03-24 | 200 | main, legacy |
| https://sansword.io/mastermind/ | `mastermind` | Mastermind game with AI | 2026-12-22 | 200 | main, legacy |
| https://sansword.io/visualize_sort/ | `visualize_sort` | Sort Visualization | 2021-10-14 | 200 | master, legacy |
| https://sansword.io/pixel_table/ | `pixel_table` (fork) | 圖片轉像素圖(表格版) | 2021-08-27 | 200 | master, legacy |
| https://sansword.io/brainless_murder_news_reporter/ | `brainless_murder_news_reporter` | 腦殘殺人犯新聞產生器 (root forwards to `/demo/`) | 2026-12-22 | 200 | gh-pages, legacy |
| https://sansword.io/img-touch-canvas/ | `img-touch-canvas` (fork) | Img-touch-canvas | 2015-04-22 | 200 | gh-pages, legacy |
| https://sansword.io/kp/ | `kp` (fork) | 柯 P 滑出來對你說政見 | 2014-08-22 | 200 | gh-pages, legacy |
| https://sansword.io/TiSAOpenHearing/ | `TiSAOpenHearing` | 兩岸服務貿易協議 公聽會逐字稿 | 2014-03-27 | 200 | gh-pages, legacy |
| https://sansword.io/SMC-Compiler/ | `SMC-Compiler` | SansWord/SMC-Compiler (PDL compiler) | 2011-09-05 | 200 | gh-pages, legacy |

## 2. Pages inside this repo (`sansword.github.io`)

All URLs are `https://sansword.io/<path>`.

### Recent projects (2025–2026)

| Path | Title | Updated |
|---|---|---|
| `balcony-blanket/` | 陽台上的小被被 | 2026-12-21 |
| `fan-chifei-on-chen-hsingyu/` (+ `tao.html`, `mirror-news.html`, `opinion.html`) | 范琪斐與陳幸妤：2009 年那場追訪 | 2026-12-21 |
| `tan_bo_loser/` | 等無 × 魯之歌 | 2026-11-12 |
| `3_politicians_slot_machine/` (+ `tune.html`) | 三巨頭拉罷 | 2026-10-02 |
| `team_fire_kog/` | 同一個瞬間，每一個視角 | 2026-07-31 |
| `guasi/` | 我是 guasi — 產品概念 | 2026-06-15 |
| `guasi-pitch/` | 我是 guasi — 產品概念 (duplicate of `guasi/`) | 2026-06-14 |
| `slides/rag-evaluation/rag-evaluation.html` | RAG Evaluation | 2026-06-02 |
| `conversation_with_song_20161230/` | Conversation with Song (2016-12-30) | 2026-04-24 |
| `33_bld_practice_tool/` | Rubik's Cube 3BLD practice tool | 2025-09-25 |

### Writing

| Path | Title | Updated |
|---|---|---|
| `sans_blog/` | Writing — SansWord (blog index) | 2026-12-21 |
| `sans_blog/doc-tree/` | The Document Tree | 2026-12-21 |
| `sans_blog/doc-tree/how-to-tell/` | How to tell if the document tree is working | 2026-12-21 |
| `sans_blog/tiny-ai-bootcamp/` | My Tiny AI Bootcamp | 2026-12-21 |
| `sans_blog/sd_mock/` (+ `leaderboard`, `interview`, `mock`, `ai-prep`) | Leaderboard System Design — A Study Guide | 2026-12-21 |
| `posts/enigma_cracking_with_claude.html` / `_zh.html` | From 610,000 Years to 4.4 Seconds / 從 61 萬年到 4.4 秒 | 2026-12-21 |
| `posts/cayley_formula_interactive.html` / `_zh_TW.html` | Cayley's Formula — Interactive Prüfer Sequence | 2026-09-19 |
| `posts/claude_code_low-priority-command.html` | /low-priority — Claude Code 指令速覽 | 2026-09-02 |

Not yet committed: `sans_blog/landing.html`, `sans_blog/leaderboard-guide/`.

### Older projects (before 2025)

| Path | Title | Updated |
|---|---|---|
| `sansword_ishin/` | 文楷、以馨結婚網站 (wedding site) | moved 2026-12-22, content 2014 |
| `nccu_fhl/` | "hello world" placeholder | 2024-10-12 |
| `mastermind/` | Mastermind game (unreachable: the `mastermind` repo wins at `/mastermind/`) | 2023-03-03 |
| `p5snake/` | Auto Undead Snake using P5.js | 2021-03-07 |
| `p5snakeplay/` | Auto Undead Snake using P5.js (playable) | 2021-03-07 |
| `2020_birtyday_luck_rank/` | 2020年日本生日運勢排行榜 | 2019-12-02 |
| `history/` | (blank page with an image) | 2018-10-25 |
| `vote_v2.html` | 投票用白板 | 2016-10-10 |
| `goat_mug_query/` | Mug shipping calculator (untitled) | 2016-02-18 |
| `phoebe/` | 輔大政大聯合詩班練習須知檔案區 | 2015-11-20 |
| `historyPolyFill/` | History API polyfill test (untitled) | 2015-08-04 |
| `ryan/` | 栗子萊恩婚禮詩班練習須知檔案區 | 2015-05-21 |

### Non-page files (moved into `files/` on 2026-12-22, pending review)

| Path | Contents | Updated |
|---|---|---|
| `files/print/` | `hk_bookstore.pdf` | 2026-07-15 |
| `files/feedtest/` | `feed.xml` | 2020-04-13 |
| `files/backups/` | archived videos and an HTML article | 2018-11-08 |
| `files/wkd/` | obituary images | 2018-05-16 |
| `files/bronze/` | 2 PDFs (stickers, mail) | 2017-01-20 |
| `files/xxxxcat/` | one MP4 | 2017-01-06 |
| `files/cached_page/` | 2 saved Facebook pages (128 files) | 2016-12-01 |
| `files/sansword_cv_2015_blank.pdf` | 2015 CV PDF | 2016-06-21 |
| `files/pdf/` | test doc/html/pdf | 2015-03-03 |
| `files/test.html`, `files/test.weinre.html` | test pages | 2014-11-11 |
| `files/carousal/` | food photos from a theme demo | 2014-05-13 |
| `files/seeds.zip` | archive | 2016-12-21 |

## Things to decide for the index

- Which of the **17 repos + ~30 in-repo pages** to show, and which to leave unlisted (tests, placeholders, file dumps).
- **Grouping:** by kind (tools / games / writing / civic-political / personal), by year, or active vs archive.
- Whether `sans_blog/` stays the writing index and the root index links to it, or the root index lists posts directly.
