<a id="hero"></a>
<div align="center">

<img src="./docs/readme/hero-banner.svg" width="100%" alt="Yehia Mohammed — Software Engineer, AI Product Builder and Tech Educator. Animated banner with live status, the Understand-Build-Improve build loop, and verified repository metrics."/></a>

<br/>

<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml/badge.svg" alt="Profile quality workflow passing"/></a>
<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-banner-gif.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-banner-gif.yml/badge.svg" alt="Banner GIF workflow passing"/></a>
<a href="https://github.com/yehia-official/yehia-official/actions/workflows/snake.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/snake.yml/badge.svg" alt="Contribution snake workflow passing"/></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-9C8BFF?style=flat-square" alt="MIT License"/></a>
<a href="#toolkit"><img src="https://img.shields.io/badge/Python-3.12-3670A0?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.12"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=flat-square" alt="WorkflowGuard npm version"/></a>

<br/>
<sub>There is no separate deployment target — this repository <strong>is</strong> the live profile at <a href="https://github.com/yehia-official">github.com/yehia-official</a>. Badges above are GitHub-native workflow statuses plus standard shields; all were re-checked on 2026-12-20 (see <a href="#security-scope">Verification Scope</a>).</sub>

<br/>

<a href="#executive-summary">**Executive Summary**</a>　·　<a href="#snapshot">**Snapshot**</a>　·　<a href="#selected-work">**Visual Tour**</a>　·　<a href="#story">**Full Story**</a>　·　<a href="#engineering">**Engineering**</a>　·　<a href="#architecture">**Architecture**</a>　·　<a href="#work-together">**Work Together**</a>　·　<a href="#security-scope">**Security &amp; Honesty**</a>　·　<a href="#developer-guide">**Developer Guide**</a>

</div>

---

<a id="executive-summary"></a>
<details>
<summary><strong>🌐 Bilingual Executive Summary (English / العربية)</strong> — 30 seconds, both languages</summary>

<br/>

**English.** This repository is my GitHub profile rendered as an engineering artifact: not a decorated landing page, but a **self-verifying system**. Continuous integration parses every SVG as strict XML, resolves every relative link on disk, and enforces a three-section content contract on every push and pull request — 230 of 230 runs of the three active workflows are green. The animated banner you see above is generated from a committed SVG source by a committed Python pipeline, not hand-exported. Every number on this page is traceable to `git log`, the GitHub API, or a GitHub Actions run — and where something could not be verified from this build environment, the page says so instead of guessing. It serves four audiences at once: **recruiters and hiring managers** who need receipts, **clients and companies** who need to see shipped product work, **engineers** who want architecture and ledgers, and **Arabic-speaking learners** who benefit from the education work linked throughout.

**العربية.** هذا المستودع هو ملفي الشخصي على GitHub مصاغًا كقطعة هندسية: ليست صفحة تجميلية، بل **نظام ذاتي التحقق**. تتحقق خطوات النشر الآلية من كل ملف SVG بوصفه XML صالحًا، ومن وجود كل رابط نسبي على القرص، ومن وجود الأقسام المطلوبة في الصفحة، في كل عملية دفع أو طلب دمج — ونسبة النجاح 230 من 230 عملية لثلاث سير عمل نشطة. البانر المتحرك أعلاه مولَّد من ملف SVG محفوظ في المستودع عبر مسار Python محفوظ أيضًا، لا صُدِّر يدويًا. كل رقم في هذه الصفحة يمكن رجوعه إلى سجل Git أو واجهة GitHub API أو سجل عمليات GitHub Actions؛ وحيث تعذّر التحقق من شيء من بيئة البناء هذه، تقول الصفحة ذلك صراحةً بدل التخمين. تخدم الصفحة أربع جمهورات في وقت واحد: **الموظفون ومسؤولو التوظيف** الذين يحتاجون إلى أدلة، **العملاء والشركات** الذين يريدون رؤية أعمال منتج مُسلَّمة، **المهندسون** الذين يريدون الهيكلية وسجلات الدمج، و** المتعلمون الناطقون بالعربية** الذين يستفيدون من أعمال التعليم الموصولة في الصفحة.

</details>

---

<a id="snapshot"></a>
## Executive Snapshot

**Why this is not just another portfolio README.** Most profile pages *assert*; this one **demonstrates**. Three properties make the difference:

1. **It is gated, not decorated.** A CI job (`profile-quality.yml`) runs `scripts/validate_profile.py` on every push and pull request: it parses all SVG assets as strict XML, resolves every `./…` reference against the working tree (rejecting paths that escape the repository), and fails if three contract sections go missing. The page you are reading cannot silently break.
2. **Its artwork is produced by committed code.** The flagship banner GIF (1600×500, 12 frames, 256-colour shared palette, 3,621,976 bytes) is regenerated by `scripts/generate_profile_gif.py` inside GitHub Actions whenever its SVG source changes — the same source lives at `assets/profile-hero.svg`, and the five new narrative visuals in `docs/readme/` are hand-built SMIL SVGs that add **zero bytes to any application bundle** because this repository ships no application.
3. **Every claim carries a receipt.** Each metric below names its own source command. Where a claim could not be re-verified from this sandbox (two live demo URLs, shields.io image delivery), it is labelled as such in the [Verification Scope](#security-scope).

**Who it serves:** hiring managers and recruiters evaluating verifiable engineering history · clients and companies scoping product or AI-automation work · engineers reviewing architecture and process · Arabic-speaking learners and educators reached through the linked teaching work.

### Verified-only metrics (all re-checked 2026-12-20)

| Metric | Value | Source of truth |
|---|---|---|
| Commits on `main` | **45** | `git rev-list --count main` |
| Merged pull requests (this repo) | **6** — #6, #8, #10, #11, #12, #14 | `gh pr list --state merged` |
| Closed without merge | **1** — #13 (superseded by #14) | `gh pr list --state closed` |
| Issues closed | **7 of 7** | `gh issue list --state closed` |
| Active CI workflows | **3** — quality, banner-GIF, snake | `.github/workflows/` |
| Runs of active workflows | **230 / 230 green (100%)** — 36 + 3 + 191 | GitHub Actions API |
| Historical failed runs | 446 — **all** from two workflows removed in PRs #8 and #10 | GitHub Actions API (676 runs total) |
| `validate_profile.py` CI median | **11 s** (range 7–19 s, n=36, 100 % success) | Actions run durations |
| Banner GIF build median | **20 s** (n=3, 100 % success) | Actions run durations |
| SVG assets on disk | **11** — 6 in `assets/`, 5 new in `docs/readme/` | file system |
| First commit → latest commit | **2026-07-25** (`0295e9f`, 15 files / 1,053 lines) → **2026-12-19** (`f73bcdf` = GitHub-reported merge commit of PR #14) | `git log` |
| Merged PRs verified across GitHub | **57** — 6 here + 49 across six sibling repos + 2 upstream | `gh pr list` per repository |
| Releases / tags | **0 / 0** (profile repos version through PRs, not releases) | `gh release list` |
| Stars / forks | **1 / 0** | GitHub API |
| License | **MIT** — © 2026 Yehia Mohammed | `LICENSE` |

> No user counts, uptime figures, performance percentages, launch dates, or testimonials appear anywhere on this page — because none exist in this repository to report.

---

<a id="selected-work"></a>
## Selected work — Visual Tour

Real assets from this repository, nothing staged for the screenshot.

<table>
<tr>
<td width="50%" valign="top">

**Animated flagship banner** — the live artifact, generated by CI

<img src="./assets/profile-hero.gif" width="100%" alt="Animated profile banner: I build things that move ideas, with an Understand-Build-Improve build loop and connected AI and product cards. Light signals travel the connectors on a loop."/>

<sub>`assets/profile-hero.gif` · 3,621,976 B · 1600×500 · 12 frames · regenerated by `profile-banner-gif.yml`</sub>

</td>
<td width="50%" valign="top">

**Contribution snake** — published daily from this repo's `output` branch

<img src="https://raw.githubusercontent.com/yehia-official/yehia-official/output/github-contribution-grid-snake-dark.svg" width="100%" alt="Animated snake eating through the GitHub contribution grid, generated by the Platane snk action and published to the output branch."/>

<sub>Generated by `snake.yml` (Platane/snk v3) · file verified via GitHub API: 40,515 B on `output`</sub>

</td>
</tr>
</table>

**Social cards — all five original covers (1200×630 each, drawn as SVG in `assets/`):**

<table>
<tr>
<td width="33%" valign="top"><img src="./assets/project-assessly.svg" width="100%" alt="Assessly cover card — AI-powered academic assessment platform."/><sub><strong>Assessly</strong> · AI assessment</sub></td>
<td width="33%" valign="top"><img src="./assets/project-ai-creator.svg" width="100%" alt="AI Creator Operating System cover card — automated research-to-content workflow."/><sub><strong>AI Creator OS</strong> · n8n automation</sub></td>
<td width="33%" valign="top"><img src="./assets/project-opening.svg" width="100%" alt="GDGOC Opening cover card — event registration and ticketing platform."/><sub><strong>GDGOC Opening</strong> · ticketing</sub></td>
</tr>
<tr>
<td width="33%" valign="top"><img src="./assets/project-mini-tharwat.svg" width="100%" alt="Mini Tharwat cover card — Arabic-first career development platform."/><sub><strong>Mini Tharwat</strong> · Arabic-first HR</sub></td>
<td width="33%" valign="top"><img src="./assets/project-erd-craft.svg" width="100%" alt="ERD Craft cover card — visual database design workspace."/><sub><strong>ERD Craft</strong> · schema design</sub></td>
<td width="33%" valign="top" align="center">

**Founder showcase**

<img src="./assets/profile-hero.svg" width="100%" alt="Profile hero SVG source — dark editorial banner reading I build things that move ideas, with a build-loop card and AI and product cards."/>

<sub>The SVG source behind the GIF above — committed, diffable, and the single source of truth.</sub>

</td>
</tr>
</table>

**Selected products** (live routes re-checked 2026-12-20 unless noted):

| # | Product | What it is | Stack | Route |
|---|---|---|---|---|
| 01 | **Assessly** <sub>(formerly Quizzy)</sub> | AI-powered academic assessment: student / teacher / admin experiences, timed exams, question banks, AI-assisted import | Next.js · TypeScript · Firebase · Google Genkit | [quizzy-hxi6.vercel.app](https://quizzy-hxi6.vercel.app) — <sub>⚠ not reachable from this build sandbox; link retained from existing repo docs</sub> |
| 02 | **AI Creator Operating System** | Self-hosted n8n research→rank→write→distribute→report pipeline | n8n · LLMs · APIs | [Repository](https://github.com/yehia-official/Ai-creator-operating-system) |
| 03 | **GDGOC Opening 2027** | Registration → payment review → QR ticket → event-day check-in; protected admin sessions, rate limiting, audit logs | Next.js · TypeScript · PostgreSQL · Drizzle | [gdgcalazhar.com/opening2027](https://www.gdgcalazhar.com/opening2027) — <sub>✓ live: Season 8 event, 12 Dec 2026, 30 EGP, QR delivery</sub> |
| 04 | **Mini Tharwat** | Bilingual, Arabic-first career/HR site wired to an operations dashboard (leads, content, projects, graduate stories) | Next.js 16 · React 19 · TypeScript · PostgreSQL · Drizzle | [mini-tharwat-v2.vercel.app](https://mini-tharwat-v2.vercel.app) — <sub>✓ live: Arabic RTL services, apply routes, blog</sub> |
| 05 | **ERD Craft** | Local-first schema editor **plus** collaborative workspace: live sync, validated editing, schema diffs, migration-safety review, server-side AI proposals | Next.js · React · TypeScript · Supabase · Yjs · Hocuspocus | [erd-craft.vercel.app](https://erd-craft.vercel.app/) — <sub>✓ live: dashboard route responds</sub> · [Source](https://github.com/yehia-official/ERD-Craft) |

---

<a id="story"></a>
## The Complete Story (Zero → Production)

<img src="./docs/readme/build-journey.svg" width="100%" alt="Animated timeline drawing itself across six chapters: first commit 25 July 2026 with 15 files, README iteration on 2 August, visual portfolio era on 15 December with pull requests 6, 8, 10, 11 and 12, milestone log on 16 December, pull request 14 merged on 18 December, and head commit f73bcdf on 19 December."/>

### Chapter 1 — 2026-07-25 · Zero → skeleton
**The challenge:** start an empty profile repository with honest community plumbing instead of placeholder widgets.
**What shipped:** root commit `0295e9f` — **15 files, 1,053 insertions**: the profile `README.md`, three automation workflows (snake, metrics, blog-feed), `FUNDING.yml`, issue + PR templates, Contributor Covenant `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, MIT `LICENSE`, `.gitignore`, and the `assets/` convention with its own README. Unverifiable items were explicitly marked `TODO` rather than faked — a rule the changelog still records.

### Chapter 2 — 2026-08-02 · Content iteration
**The challenge:** the first draft was structurally right but read like a template.
**What shipped:** five direct `Update README.md` commits refining positioning and copy before any visual work began.

### Chapter 3 — 2026-12-15 · The visual era + CI gate (32 commits, 5 merged PRs)
**The challenge:** a profile full of unverified widgets and two workflows failing on every schedule — credibility was leaking.
**What shipped, in order:**
- **Six original SVG assets** — the 1600×500 hero and five 1200×630 social covers — plus a full redesign as a visual portfolio.
- **PR #6** *(merged 12:18 UTC)* — `scripts/validate_profile.py` + `profile-quality.yml`: strict XML parsing, on-disk link resolution with path-escape rejection, and a three-section content contract on every push/PR. **36 runs since, all green.**
- **The banner pipeline** (commits `0f84fe6` → `9f75def` → `3560f85`) — CairoSVG + Pillow generator, 12-frame quantized GIF, and a path-filtered workflow that commits only when the artifact actually changes, with dimension/frame-count assertions that fail the build on regression.
- **PR #8** *(merged 12:19 UTC)* — removed the blog-feed workflow after **288 consecutive failed runs**.
- **PR #10** *(merged 12:20 UTC)* — removed the metrics workflow after **158 failed runs** caused by a missing `METRICS_TOKEN`.
- **PR #11** *(merged 14:15 UTC)* — the verified engineering-improvements showcase.
- **PR #12** *(merged 19:06 UTC)* — honest disclosure that ERD Craft's source is private where previously implied public.
- Same day, **WorkflowGuard v0.5.0** published to npm (22:19 UTC) and featured on the profile.

### Chapter 4 — 2026-12-16 · The milestone ledger (5 commits)
**The challenge:** sibling repositories shipped real reliability and security fixes with no consolidated record.
**What shipped:** profile sections documenting GENO's 504 timeout classification ([#5](https://github.com/yehia-official/geno/pull/5), [#6](https://github.com/yehia-official/geno/pull/6)), WorkflowGuard's secret-detection fix ([#8](https://github.com/yehia-official/workflowguard/pull/8)), and Python Prep's AI-input bounds ([#8](https://github.com/yehia-official/Python-Prep/pull/8)); duplicate entries removed; **PR #13** opened on branch `docs/fix-profile-project-links` and **closed without merge** — superseded rather than force-landed.

### Chapter 5 — 2026-12-18 → 12-19 · Current state
**The challenge:** fold two days of corrections into one reviewable change.
**What shipped:** **PR #14** *(`docs/profile-refresh-20261219`, merged 2026-12-18 22:41 UTC; GitHub reports its merge commit as `f73bcdf`)* — the portfolio and contribution-history refresh that defines today's baseline — plus one direct README correction (`1148678`). This rebuild continues that line on the current branch.

<details>
<summary><strong>📑 Full pull-request ledger for this repository</strong> (6 merged · 1 closed · click to expand)</summary>

<br/>

| PR | Title | Branch | State | Merged / closed (UTC) | Impact |
|---|---|---|---|---|---|
| [#6](https://github.com/yehia-official/yehia-official/pull/6) | Add automated validation for profile README assets | `chore/profile-readme-validation` | 🟢 Merged | 2026-12-15 12:18:11 | Introduced `validate_profile.py` + `profile-quality.yml`; 36/36 green since |
| [#8](https://github.com/yehia-official/yehia-official/pull/8) | Remove broken scheduled blog-feed workflow | `chore/remove-broken-blog-feed` | 🟢 Merged | 2026-12-15 12:19:03 | Ended 288 consecutive failed runs |
| [#10](https://github.com/yehia-official/yehia-official/pull/10) | Remove inactive metrics workflow | `chore/remove-broken-metrics` | 🟢 Merged | 2026-12-15 12:20:48 | Ended 158 failed runs; closed issue #9 |
| [#11](https://github.com/yehia-official/yehia-official/pull/11) | docs: showcase verified engineering improvements | `docs/profile-engineering-showcase` | 🟢 Merged | 2026-12-15 14:15:55 | Added receipted cross-repo engineering table |
| [#12](https://github.com/yehia-official/yehia-official/pull/12) | docs(profile): clarify private ERD Craft source | `chore/private-source-disclosure` | 🟢 Merged | 2026-12-15 19:06:56 | Corrected source-availability claims |
| [#13](https://github.com/yehia-official/yehia-official/pull/13) | docs(profile): refresh portfolio and contribution history | `docs/fix-profile-project-links` | ⚪ Closed (not merged) | 2026-12-16 10:57:24 | Superseded by #14; deliberately not force-landed |
| [#14](https://github.com/yehia-official/yehia-official/pull/14) | docs(profile): refresh portfolio and contribution history | `docs/profile-refresh-20261219` | 🟢 Merged | 2026-12-18 22:41:18 | Merge commit `f73bcdf` = current `main` head |

<sub>Verify yourself: `gh pr list --repo yehia-official/yehia-official --state all`</sub>

</details>

---

<a id="engineering"></a>
## Signature Engineering Deep-Dive

<img src="./docs/readme/feature-showcase.svg" width="100%" alt="Signature engineering strip: source SVG of 7,485 bytes flows through CairoSVG and Pillow rendering with a shared 256-colour palette into a 3,621,976 byte GIF, guarded by a CI-verified check; alongside measured CI benchmarks of 11 seconds validation, 20 seconds banner build and 23 seconds snake render, with 230 of 230 runs green across 36 plus 3 plus 191 runs."/>

**The differentiator: a build pipeline for the profile itself.** Two committed Python programs — `scripts/generate_profile_gif.py` and `scripts/validate_profile.py` — turn a static page into a continuously verified artifact.

### Measured benchmarks (medians from real Actions runs, 2026-12-20)

| Stage | Median | n | Success | Evidence |
|---|---|---|---|---|
| `validate_profile.py` (every push + PR) | **11 s** (7–19 s) | 36 | 100 % | `profile-quality.yml` run history |
| Banner GIF build (path-filtered) | **20 s** | 3 | 100 % | `profile-banner-gif.yml` run history |
| Snake render + publish (daily cron + push) | **23 s** | 191 | 100 % | `snake.yml` run history |
| **All active workflows combined** | — | **230** | **100 %** | Actions API |

**Pipeline facts (from the code, not marketing):** source SVG **7,485 B** → output GIF **3,621,976 B**, **1600×500**, **12 frames × 120 ms** (1.44 s loop), one **shared 256-colour median-cut palette** across all frames with **Floyd–Steinberg dithering** so cyan/violet/white highlights survive quantization; the generator computes travelling light signals along cubic-Bézier connectors so no text ever moves between frames.

**Trade-offs, stated honestly:**
- **Committed artifact vs. build-time-only output.** The ~3.5 MB GIF lives in git inside a ~4.8 MB repository (GitHub API `size: 4778` KB). Accepted deliberately: the profile renders instantly for every visitor, and the workflow's idempotence check (`git diff --cached --quiet` → *"already up to date"*) keeps the commit noise at zero when nothing changed.
- **One shared palette vs. per-frame palettes.** Slightly more banding than per-frame optimization, in exchange for colour continuity across the loop and a single quantization pass.
- **Path-filtered triggers vs. run-everything.** The banner workflow watches exactly three paths (`assets/profile-hero.svg`, `scripts/generate_profile_gif.py`, its own workflow file) — README-only edits never pay the 20 s build.

**Fallback & resilience design:**
- **Regression gate:** the generator re-opens its own output and raises unless dimensions are exactly 1600×500 **and** frame count is exactly 12 — a bad artifact fails CI instead of shipping.
- **Blast-radius isolation:** the snake workflow publishes only to the `output` branch (2 generated files + `.nojekyll`); `main` never receives generated clutter. The GIF workflow is the only writer of `assets/profile-hero.gif`.
- **PR-before-merge:** validation runs on `pull_request` too, so a broken link or malformed SVG is caught before review completes — PR #13/#14 both went through this gate.
- **No secrets required for the core loop:** quality and banner workflows run on the automatically provided `GITHUB_TOKEN` with least-privilege `permissions` blocks; nothing external is needed to keep the page green.

---

<a id="architecture"></a>
## System Architecture

<img src="./docs/readme/architecture-flow.svg" width="100%" alt="Architecture diagram: readers reach the GitHub edge, which renders README.md from local assets and docs plus external badge CDNs; pushes and pull requests fan out to three CI workers — profile quality validation, banner GIF generation committing back to main, and snake publishing to the output branch — feeding git stores and an actions-secrets box, with a CI quality gate rail running along the bottom."/>

```mermaid
flowchart TB
    R["Readers<br/>recruiters · clients · peers"] --> G["GitHub edge<br/>camo proxy · raw SVG/GIF"]
    G --> RENDER["README.md render<br/>markdown + embedded SVG"]

    subgraph REPO["yehia-official/yehia-official"]
        A["assets/<br/>hero SVG + GIF + 5 covers"]
        D["docs/readme/<br/>5 SMIL narrative SVGs"]
        W["GitHub Actions<br/>3 active workflows"]
    end

    A --> RENDER
    D --> RENDER
    EXT["External badge CDNs<br/>shields.io (unverified from sandbox)"] -.-> RENDER

    PUSH["push / pull_request → main"] --> W
    W --> V["profile-quality.yml<br/>validate_profile.py<br/>XML · links · sections"]
    W --> B["profile-banner-gif.yml<br/>CairoSVG + Pillow<br/>path-filtered commit"]
    W --> S["snake.yml<br/>Platane/snk · daily cron"]

    B -->|commits| A
    S -->|publishes| OUT["output branch<br/>2 generated SVGs"]
    V --> GATE{"CI QUALITY GATE<br/>green badge required"}
    GATE --> RENDER

    classDef gate fill:#13241F,stroke:#8EF0D0,color:#F4F7FB
    classDef gen fill:#12202F,stroke:#69D8FF,color:#F4F7FB
    class GATE gate
    class V,B,S gen
```

### Tech stack (this repository)

| Layer | Technology | Why it is here |
|---|---|---|
| Runtime | **Python 3.12** (3.11+ locally) | Only dependency surface the repo actually has — no `package.json`, no framework |
| Rendering | **CairoSVG + Pillow** (system `libcairo2`) | Deterministic SVG→raster for the banner GIF inside CI |
| Automation | **GitHub Actions** — 3 workflows, least-privilege `permissions` blocks | Validation, artifact generation, scheduled publishing — no app server exists or is needed |
| Publishing | **Platane/snk v3** + `peaceiris/actions-gh-pages` → `output` branch | Isolated generated content, `main` stays hand-authored |
| Content | **Markdown + SVG/SMIL** | Zero runtime, zero external fonts in artwork, diffable visuals |
| Version control | **Git** as the only "database" | 45 commits, 6 merged PRs — the entire state of the system |

### Key architectural choices

- **Why credentials stay server-only.** The repository contains no `.env` and stores no secrets. Generator and validation jobs use the ephemeral `GITHUB_TOKEN` scoped by inline `permissions:` (`contents: read` for quality; `contents: write` only for the two artifact jobs that must commit). The historical `METRICS_TOKEN` belonged to the metrics workflow **removed in PR #10** — no live workflow reads it. There is no `pull_request_target` anywhere, so fork PRs cannot exfiltrate secrets.
- **Why artwork lives in `docs/readme/`.** The five narrative SVGs sit outside `assets/` so they are (a) outside the banner workflow's three trigger paths — narrative edits never rebuild the GIF — and (b) outside any production bundle, which is trivially true here because the repository deploys no application: the "site" is GitHub's own renderer.
- **Why validation is a contract, not a linter.** `validate_profile.py` enforces existence (links), well-formedness (XML), and identity (three required sections) — the minimal set that keeps a *storytelling* page honest. It also rejects any reference whose resolved path escapes the repository root.

---

<a id="toolkit"></a>
## Toolkit

| Layer | Tools |
|---|---|
| Languages & core | TypeScript · JavaScript · Python · C++ |
| Application engineering | Node.js · React · Next.js (15/16) · Tailwind · Vite |
| Data & delivery | PostgreSQL · Drizzle ORM · Firebase · MongoDB · Vercel · Git/GitHub |
| AI & automation | Google Genkit · n8n · LLM APIs |
| Profile-repo toolchain | Python 3.12 · CairoSVG · Pillow · GitHub Actions · Platane/snk · SMIL SVG |

---

<a id="proof"></a>
## Proof & Real Voices

**Stated plainly: this repository contains no testimonials, quotes, case-study documents, or press mentions — so none are shown.** Displaying borrowed praise from another product's marketing page would violate the rule this whole README is built on. Instead, the proof that *does* exist here, in its original form:

| Proof artifact | What it demonstrates | Where |
|---|---|---|
| 230/230 green Actions runs | The page validates itself on every change | [Actions run history](https://github.com/yehia-official/yehia-official/actions) |
| 6 merged + 1 closed PR ledger | Reviewable, dated, receipted change history | [PRs](https://github.com/yehia-official/yehia-official/pulls) · ledger above |
| npm publish `@yehia-official/workflowguard@0.5.0` | Real package: latest **0.5.0 published 2026-12-15 22:19 UTC**, 5 versions on the registry | [npm registry](https://www.npmjs.com/package/@yehia-official/workflowguard) |
| 49 merged PRs across six sibling repos + 2 upstream merges | Sustained delivery beyond this profile | ERD Craft (18) · Python Prep (9) · WorkflowGuard (7) · GENO (6) · AI Creator OS (6) · FormPulse (3) · [dial-coder #118](https://github.com/tokenshore/dial-coder/pull/118) · [cartiq-sdk-ts #14](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14) |
| `output` branch artifacts | The automation actually runs, daily | 2 snake SVGs (40,515 B each) + `.nojekyll` |

If you have feedback on any of this work, the [contact routes below](#work-together) reach me directly — genuine quotes from collaborators may be added here in future, with attribution and permission, when they exist.

---

<a id="work-together"></a>
## Let's connect · Work together

**Have a product idea, an AI initiative, or a role worth filling?** Here is exactly how to engage, and what you will get:

| You are | What you get | Start here |
|---|---|---|
| **Hiring manager / recruiter** | A verifiable engineering record: 57 merged PRs, CI evidence, architecture docs — reproduce any claim with one `gh` command (see [Developer Guide](#developer-guide)) | [LinkedIn](https://www.linkedin.com/in/yehia-mohammed-1518a1222/) · this README |
| **Client with a product idea** | Full-lifecycle delivery across the stack shown in [Selected work](#selected-work): assessment platforms, ticketing with payments + QR, Arabic-first RTL products, collaborative tools | [Email](mailto:yahiamohammedyup@gmail.com) · [LinkedIn](https://www.linkedin.com/in/yehia-mohammed-1518a1222/) |
| **Company needing AI / automation** | n8n pipelines, LLM-backed features, and shippable developer tooling — start with the published package | [WorkflowGuard on npm](https://www.npmjs.com/package/@yehia-official/workflowguard) · [AI Creator OS](https://github.com/yehia-official/Ai-creator-operating-system) · [GENO](https://github.com/yehia-official/geno) |
| **Developer / open-source peer** | Contribution-ready repos: SECURITY policies, CONTRIBUTING guides, issue templates, CI | [CONTRIBUTING.md](./CONTRIBUTING.md) · [WorkflowGuard](https://github.com/yehia-official/workflowguard) · [ERD Craft](https://github.com/yehia-official/ERD-Craft) |
| **Arabic-speaking learner / educator** | Practical learning paths in Arabic-first formats | [Python Prep](https://python-prep.netlify.app/) ✓ live · [GDGC HTML Course](https://gdgc-2026.vercel.app) ⚠ unreachable from sandbox |

**Live routes re-checked 2026-12-20:** ✓ [gdgcalazhar.com/opening2027](https://www.gdgcalazhar.com/opening2027) · ✓ [mini-tharwat-v2.vercel.app](https://mini-tharwat-v2.vercel.app) · ✓ [erd-craft.vercel.app](https://erd-craft.vercel.app/) · ✓ [python-prep.netlify.app](https://python-prep.netlify.app/) · ⚠ [quizzy-hxi6.vercel.app](https://quizzy-hxi6.vercel.app) and [gdgc-2026.vercel.app](https://gdgc-2026.vercel.app) not reachable from this build sandbox (network allowlist) — links retained from existing repository documentation, not independently re-confirmed.

<div align="center">

[<img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="Connect on LinkedIn"/>](https://www.linkedin.com/in/yehia-mohammed-1518a1222/)
[<img src="https://img.shields.io/badge/Send_an_Email-EA4335?style=for-the-badge&amp;logo=gmail&amp;logoColor=white" alt="Send an email"/>](mailto:yahiamohammedyup@gmail.com)
[<img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="Follow on GitHub"/>](https://github.com/yehia-official)

</div>

---

<a id="security-scope"></a>
## Security, Accessibility & Honest Verification Scope

### Concrete controls implemented in this repository

| # | Control | Evidence |
|---|---|---|
| 1 | **Least-privilege workflow permissions** — `contents: read` for validation; `contents: write` only for the two artifact jobs | `permissions:` blocks in all three workflows |
| 2 | **No `pull_request_target` anywhere** — fork PRs run read-only validation with no secret access | `.github/workflows/*.yml` |
| 3 | **Path-filtered triggers** — banner rebuilds watch exactly three paths | `on.push.paths` in `profile-banner-gif.yml` |
| 4 | **Path-escape rejection** — any README reference resolving outside the repo root fails CI | `validate_profile.py` (`Path escapes repository`) |
| 5 | **Strict XML gate on every SVG** in `assets/` (+ the five `docs/readme/` SVGs were parsed strictly during this rebuild — all OK) | `ET.parse` in validator · audit output |
| 6 | **No stored secrets** — only the ephemeral `GITHUB_TOKEN`; the historical `METRICS_TOKEN` left with the workflow removed in PR #10 | workflows · `SECURITY.md` |
| 7 | **Disclosure-first policy** — private `SECURITY.md` reporting via GitHub Security Advisories; MIT license; Contributor Covenant; issue/PR templates | `SECURITY.md` · `CODE_OF_CONDUCT.md` · `.github/` |
| 8 | **Generated-content isolation** — snake publishes only to `output`; the GIF job is the sole writer of its artifact | workflow configs · branch inspection |

### Accessibility implemented

- Every SVG — the five new artworks and the originals — carries `role="img"`, a full `aria-label`, and a `<title>` element; all `<img>` tags have descriptive `alt` text.
- **Zero external fonts or images inside any SVG** — system font stacks only (`system-ui` / `ui-monospace`), so nothing shifts or fails to load inside artwork.
- Semantic heading hierarchy, `<details>/<summary>` for long ledgers and guides, and a text-first metrics table (numbers are never encoded in images alone).
- Brand-contrast palette inherited from the real theme: `#F4F7FB` on `#080D17` (≈17:1), `#C2CEDD` on `#0B1420` (≈11:1).

### Explicitly NOT verified in this session (read this before citing anything above)

1. **No headless browser exists in this build sandbox** — GitHub.com's live rendering of the five new SMIL SVGs was **not** visually confirmed. They were validated as strict XML (`xml.etree.ElementTree`, all 5 OK) with correct dimensions, roles, and animation counts (6–17 SMIL elements each), but visual QA on github.com remains a human step.
2. **`generate_profile_gif.py` was not re-run locally** — Pillow/CairoSVG are not installed here. Its correctness rests on the workflow's own history (3/3 green, with in-script dimension/frame assertions).
3. **External image CDNs unreachable from this sandbox** (network allowlist): `shields.io` badge *images*, `raw.githubusercontent.com` fetch, `skillicons.dev`, `github-readme-stats.vercel.app`, `komarev.com`. The three GitHub-native workflow badges were confirmed **HTTP 200**; the snake SVG's existence was confirmed via the GitHub API (40,515 B on `output`). Shields endpoints follow the same pattern this README has used since v1.0.0.
4. **Two live URLs not re-confirmed:** `quizzy-hxi6.vercel.app` and `gdgc-2026.vercel.app` failed to load from this environment — they are labelled ⚠ above and retained from existing docs rather than asserted fresh.
5. **No CodeQL / secret scanning / Dependabot** is configured for this repository (GitHub API `security_and_analysis: none`) — no badge claims otherwise.
6. **Known documentation drift, disclosed not hidden:** `SECURITY.md` still lists `METRICS_TOKEN` for the removed metrics workflow, and `CONTRIBUTING.md`'s path table still names the two workflows deleted in PRs #8 and #10. `CHANGELOG.md`'s Unreleased TODO list predates the visual era (several TODOs have since landed as SVG covers). These live outside this README rebuild and are recorded here so nobody mistakes them for current state.
7. **No claim on this page** includes user counts, revenue, uptime, testimonial quotes, launch dates, or performance percentages — none exist in this repository to verify.

---

<a id="developer-guide"></a>
<details>
<summary><strong>🛠️ Developer Guide &amp; Deployment</strong> — prerequisites, environment, verification commands, repo tree</summary>

<br/>

### Prerequisites

| Requirement | Version / notes |
|---|---|
| Git | any recent version |
| Python | **3.12 in CI**, 3.11+ works locally (sandbox used 3.11.2 for validation) |
| Pillow + CairoSVG | `python -m pip install Pillow CairoSVG` — **only** needed to regenerate the banner GIF |
| `libcairo2` | `sudo apt-get install -y libcairo2` (Debian/Ubuntu; CI installs it too) |
| Node.js / npm | **not required** — this repository has no `package.json` |
| Database | **none** — there is no database, hence **no migrations to run, in any order or otherwise** |

### Environment variables / `.env` table

| Variable | Required? | Notes |
|---|---|---|
| *(none)* | — | **No `.env` file exists or is needed.** `.gitignore` blocks them defensively. |
| `GITHUB_TOKEN` | automatic | Provided by Actions; used with least-privilege `permissions` |
| `METRICS_TOKEN` | **not used anymore** | Belonged to `metrics.yml`, removed in [PR #10](https://github.com/yehia-official/yehia-official/pull/10); `SECURITY.md` still mentions it (known drift) |

### Run and verify (ordered)

```bash
# 1. Clone and enter
git clone https://github.com/yehia-official/yehia-official.git && cd yehia-official

# 2. Validate the page exactly as CI does (no extra deps needed)
python3 scripts/validate_profile.py
#    → "Profile validation passed: N local references, 6 valid SVG assets, and 3 key sections."

# 3. Strict-XML check for the narrative artwork (what this rebuild used)
python3 -c "import xml.etree.ElementTree as ET, pathlib; \
[ET.parse(p) for p in pathlib.Path('docs/readme').glob('*.svg')]; print('docs/readme SVGs: all well-formed')"

# 4. Regenerate the banner GIF (optional; needs Pillow + CairoSVG + libcairo2)
python3 scripts/generate_profile_gif.py
#    → prints byte size, frames, dimensions, palette; fails if 1600×500 or 12 frames regress

# 5. Reproduce every headline number
git rev-list --count main                    # → 45 commits
gh pr list --repo yehia-official/yehia-official --state merged   # → 6 merged PRs
gh run list --repo yehia-official/yehia-official --limit 100     # → green runs on 3 workflows
```

**Deployment model:** push to `main` (or open a PR) → `profile-quality.yml` validates → merge only on green → `profile-banner-gif.yml` rebuilds the GIF *only* if one of its three paths changed → `snake.yml` republishes `output` daily at 00:00 UTC and on every push. There is no server to deploy, no build step for the "site", and no hosting bill — GitHub renders `README.md`.

### CI workflows

| Workflow | Trigger | Permissions | Does |
|---|---|---|---|
| `profile-quality.yml` | `push` + `pull_request` → `main` | `contents: read` | Runs `validate_profile.py` on Python 3.12 |
| `profile-banner-gif.yml` | `push` → `main`, 3 specific paths | `contents: write` | Regenerates + commits GIF only when changed; asserts 1600×500 × 12 frames |
| `snake.yml` | `cron 0 0 * * *`, `push`, `workflow_dispatch` | `contents: write` | Renders contribution snakes → publishes `output` branch |

### Repository tree (clean)

```
yehia-official/
├── .github/
│   ├── FUNDING.yml                  # all platforms commented → no active funding links
│   ├── ISSUE_TEMPLATE/              # bug_report.md · feature_request.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/                   # profile-quality · profile-banner-gif · snake
├── assets/                          # profile-hero.svg + .gif · 5 social covers · README
├── docs/
│   └── readme/                      # 5 SMIL narrative SVGs (this rebuild; zero app bytes)
├── scripts/
│   ├── generate_profile_gif.py      # CairoSVG + Pillow banner pipeline
│   └── validate_profile.py          # links + XML + section contract
├── CHANGELOG.md · CODE_OF_CONDUCT.md · CONTRIBUTING.md
├── LICENSE (MIT) · README.md · SECURITY.md · .gitignore
```

<sub>Note on this rebuild: the new artwork lives in `docs/readme/`, deliberately outside `assets/` and outside the banner workflow's trigger paths (see [Architecture](#architecture)).</sub>

</details>

---

<a id="authenticity"></a>
## Content Authenticity, License & Security Policy

**Content authenticity.** Every figure on this page was re-derived on **2026-12-20** from `git log`, the GitHub API (`gh`), the npm registry, or the working tree — and each table names its source. Statements about sibling products are carried over from this repository's own documentation and labelled where they were not independently re-audited in this session. Two live URLs and one CDN class are explicitly marked ⚠/unverified above. Testimonials: none exist here, none shown. User counts, uptime, launch dates, performance percentages: deliberately absent. The `CHANGELOG.md` TODO list is partially stale (disclosed in [Verification Scope](#security-scope)); `FUNDING.yml` has every platform commented out, so **no sponsor links are active** — by design, not by oversight.

**License.** [MIT](./LICENSE) — © 2026 Yehia Mohammed. Use, fork, and remix freely with attribution retained.

**Security policy.** [SECURITY.md](./SECURITY.md) — report vulnerabilities privately via GitHub Security Advisories (never a public issue); only `main` is supported; the `output` branch is generated content. Known drift in that file's secrets table is disclosed [above](#security-scope). Community participation follows the [Code of Conduct](./CODE_OF_CONDUCT.md); contributions are welcome under [CONTRIBUTING.md](./CONTRIBUTING.md) — the most appreciated fixes are broken badges, links, and workflow improvements.

**What this page is, in one line:** a profile README that validates itself, generates its own artwork from committed source, and refuses to state anything it cannot prove.

<br/>

<img src="./docs/readme/footer-wave.svg" width="100%" alt="Closing banner: built in the open, every number verified against this repository, Yehia Mohammed, MIT license, audited 2026-12-20, no claim without a receipt."/>

<div align="center">
<sub>استمتع بالرحلة 🚀 · Built in the open · <a href="https://github.com/yehia-official/yehia-official">Source of every claim on this page</a></sub>
</div>
