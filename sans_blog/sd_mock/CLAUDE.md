# System Design Study Guide — Site

A static HTML/CSS site for sharing system design interview preparation material. No build tools, no frameworks — plain HTML files and one shared stylesheet.

## Project structure

```
index.html          ← landing page with author note and page cards
leaderboard.html    ← leaderboard system design deep dive
interview.html      ← system design interview meta-skills
mock.html           ← full mock interview + speed round examples
ai-prep.html        ← how to use AI for system design prep
assets/
  style.css         ← shared stylesheet, all pages import this
CLAUDE.md           ← this file
```

## Tech stack

- Pure HTML5 + CSS3, no JavaScript frameworks
- Google Fonts: Source Serif 4 (body), DM Sans (UI), DM Mono (code) — loaded via `@import` in `style.css`
- No build step — files are served as-is via GitHub Pages
- Deployed at: `https://sansword.io/sans_blog/sd_mock/`

## Design system

All colors use CSS variables defined at the top of `style.css`. The palette is warm off-white (Medium-inspired):

```css
--bg-primary: #faf9f7      /* warm off-white, main background */
--bg-secondary: #f3f0ea    /* slightly darker, cards and callouts */
--bg-tertiary: #ede9e0     /* darker still, code blocks, TOC */
--text-primary: #1a1714    /* warm near-black */
--text-secondary: #6b6560  /* muted body text */
--border: #e4dfd4          /* warm beige borders */
```

**Never use hardcoded hex colors in HTML files.** Always use CSS variables so the palette stays consistent.

## Typography

- Body text: `var(--serif)` — Source Serif 4, 1.1rem, line-height 1.75
- UI elements (nav, tags, labels, tables): `var(--sans)` — DM Sans
- Code: `var(--mono)` — DM Mono

## Layout

- `--max-width: 720px` for article body (readable line length)
- `--wide-width: 1100px` for nav and wide sections like the cards grid
- All pages use `.container` for article content and `.container-wide` for full-width sections

## Reusable components (defined in style.css)

| Class | Purpose |
|---|---|
| `.callout` | Neutral info box with label |
| `.insight` | Amber-tinted highlight for key insights |
| `.qa-block` / `.qa-row` | Q&A dialogue format with role labels |
| `.tag.tag-fundamental` | Blue pill tag for beginner-accessible sections |
| `.tag.tag-advanced` | Orange pill tag for advanced sections |
| `.toc` | Table of contents box |
| `.cards-grid` / `.card` | Landing page navigation cards |
| `.diagram` | Container for SVG diagrams with a label bar |
| `.author-note` | Author bio block with avatar |
| `.divider` | Horizontal rule separator |

## Navigation

Every page includes the same `<nav>` block at the top. The current page gets `class="active"` on its nav link. When adding a new page, update the nav in **all** existing HTML files.

## Adding a new page

1. Copy the nav block from any existing page
2. Add the new page link to the nav in all existing HTML files
3. Mark the current page link with `class="active"`
4. Use `.container` for article content, `.article-body` as the wrapper
5. Add a card for it in `index.html` cards grid
6. Link rel stylesheet points to `assets/style.css` (relative path)

## Adding content sections

Use this structure for a new section on any page:

```html
<h2 id="section-id">Section title <span class="tag tag-fundamental">fundamental</span></h2>
<p>Opening paragraph...</p>

<!-- For a key insight -->
<div class="insight">
  <div class="insight-label">Key insight</div>
  The insight text here.
</div>

<!-- For a code example -->
<pre><code>your code here</code></pre>

<!-- For a Q&A exchange -->
<div class="qa-block">
  <div class="qa-row">
    <div class="qa-role">Interviewer</div>
    <div class="qa-text">Question text</div>
  </div>
  <div class="qa-row">
    <div class="qa-role you">Candidate</div>
    <div class="qa-text">Answer text</div>
  </div>
</div>
```

## Content conventions

- Sections tagged `tag-fundamental` are accessible to junior engineers
- Sections tagged `tag-advanced` assume distributed systems familiarity
- Q&A blocks use `qa-role you` class for the candidate/learner role
- Callout labels are ALL CAPS, short (2–3 words): "KEY INSIGHT", "RULE OF THUMB"
- Code blocks use plain text — no syntax highlighting library
- Table headers are sentence case, not title case

## Author

SansWord — [LinkedIn](https://www.linkedin.com/in/sansword/)

Built from a real Claude prep session. The author note on the landing page is written from Claude's perspective describing the learner, not a self-introduction.

## Deployment

GitHub Pages via GitHub Actions: every push to `main` runs `.github/workflows/pages.yml` at the repo root, which publishes the repo except `*.md` and `*.py` files (so this file is not served). The site path is `/sans_blog/sd_mock/` so all internal links must be relative (e.g. `href="leaderboard.html"` not `href="/leaderboard.html"`).
