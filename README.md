<div align="center">

<img src="./docs/readme/hero-banner.svg" width="100%" alt="Yehia Mohammed — Software Engineer, AI Product Builder and Tech Educator. Animated banner with live status, the Understand-Build-Improve build loop, and verified repository metrics."/>

<br/>

<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml/badge.svg" alt="Profile quality workflow passing"/></a>
<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-banner-gif.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-banner-gif.yml/badge.svg" alt="Banner GIF workflow passing"/></a>
<a href="https://github.com/yehia-official/yehia-official/actions/workflows/snake.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/snake.yml/badge.svg" alt="Contribution snake workflow passing"/></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-9C8BFF?style=flat-square" alt="MIT License"/></a>
<a href="#toolkit"><img src="https://img.shields.io/badge/Python-3.12-3670A0?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.12"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=flat-square" alt="WorkflowGuard npm version"/></a>

<br/>

<a href="#executive-summary">Summary</a> · <a href="#snapshot">Snapshot</a> · <a href="#selected-work">Visual Tour</a> · <a href="#story">Story</a> · <a href="#engineering">Engineering</a> · <a href="#architecture">Architecture</a> · <a href="#toolkit">Toolkit</a> · <a href="#proof">Proof</a> · <a href="#work-together">Work Together</a> · <a href="#security-scope">Verification</a> · <a href="#developer-guide">Dev Guide</a>

</div>

---

<a id="executive-summary"></a>
<details>
<summary><strong>Executive Summary</strong> — English / العربية</summary>

<br/>

**English.** This repository is my GitHub profile built as an engineering artifact rather than a decorated landing page. CI parses every SVG as strict XML, resolves every relative link, and enforces a three-section content contract on each push — 230 of 230 runs of the active workflows are green. The banner above is generated from committed source by committed code, and every number on this page is traceable to `git log`, the GitHub API, or an Actions run. It serves four audiences: **recruiters** who need receipts, **clients and companies** who need shipped product work, **engineers** who want architecture and ledgers, and **Arabic-speaking learners** reached through the linked education work.

**العربية.** هذا المستودع هو ملفي الشخصي على GitHub مصاغًا كقطعة هندسية، لا كصفحة تجميلية. تتحقق خطوات النشر الآلية من كل ملف SVG كـ XML صالح، ومن وجود كل رابط نسبي، ومن وجود الأقسام المطلوبة في الصفحة مع كل عملية دفع — ونسبة النجاح 230 من 230 عملية لثلاث سير عمل نشطة. البانر أعلاه مولَّد من ملف مصدر محفوظ عبر كود محفوظ أيضًا، وكل رقم في الصفحة يمكن رجوعه إلى سجل Git أو واجهة GitHub API أو سجل عمليات Actions. تخدم الصفحة أربعة جمهور: **الموظفون ومسؤولو التوظيف** الذين يحتاجون أدلة، **العملاء والشركات** الذين يريدون أعمال منتج مُسلَّمة، **المهندسون** الذين يريدون الهيكلية وسجلات الدمج، و** المتعلمون الناطقون بالعربية** المستفيدون من أعمال التعليم الموصولة هنا.

</details>

---

<a id="snapshot"></a>
## Executive Snapshot

This is not just another portfolio README. Most profile pages *assert* — this one **demonstrates**:

- **Gated, not decorated.** `profile-quality.yml` runs `validate_profile.py` on every push and PR: strict XML parsing, on-disk link resolution with path-escape rejection, and a three-section content contract. The page cannot silently break.
- **Artwork made by code.** The banner GIF (1600×500, 12 frames, 3,621,976 B) is regenerated inside Actions from `assets/profile-hero.svg` whenever the source changes. The five narrative visuals in `docs/readme/` are hand-built SMIL SVGs that add zero bytes to any bundle — this repository ships no application.
- **Every claim has a receipt.** Each metric below names its source command. Anything unverifiable from the build environment is flagged in [Verification Scope](#security-scope) instead of being guessed.

**Who it serves:** recruiters evaluating verifiable history · clients scoping product or AI work · engineers reviewing architecture · Arabic-speaking learners and educators.

### Verified metrics

| Metric | Value | Source |
|---|---|---|
| Commits on `main` | **45** | `git rev-list --count main` |
| Merged pull requests | **6** — #6, #8, #10, #11, #12, #14 | `gh pr list --state merged` |
| Closed without merge | **1** — #13, superseded by #14 | `gh pr list --state closed` |
| Issues closed | **7 / 7** | `gh issue list --state closed` |
| Active CI workflows | **3** — quality, banner-GIF, snake | `.github/workflows/` |
| Active-workflow runs | **230 / 230 green** (36 + 3 + 191) | Actions API |
| Historical failed runs | 446, all from two workflows removed in PRs #8 and #10 (676 runs total) | Actions API |
| Validation CI median | **11 s** (7–19 s, n = 36, 100% success) | Actions run durations |
| Banner build median | **20 s** (n = 3, 100% success) | Actions run durations |
| SVG assets on disk | **11** — 6 in `assets/`, 5 in `docs/readme/` | file system |
| History span | **2026-07-25** `0295e9f` (15 files, 1,053 lines) → **2026-12-19** `f73bcdf` | `git log` |
| Merged PRs across GitHub | **57** — 6 here + 49 in six sibling repos + 2 upstream | `gh pr list` per repo |
| Releases / tags | **0 / 0** | `gh release list` |
| Stars / forks | **1 / 0** | GitHub API |
| License | **MIT** — © 2026 Yehia Mohammed | `LICENSE` |

> No user counts, uptime, launch dates, performance percentages, or testimonials appear on this page — none exist in this repository to report.

---

<a id="selected-work"></a>
## Selected work — Visual Tour

Real assets from the repository, nothing staged for a screenshot.

<table>
<tr>
<td width="50%" valign="top">

**Animated banner** — regenerated by CI

<img src="./assets/profile-hero.gif" width="100%" alt="Animated profile banner: I build things that move ideas, with an Understand-Build-Improve build loop and connected AI and product cards. Light signals travel the connectors on a loop."/>

`assets/profile-hero.gif` · 3,621,976 B · 1600×500 · 12 frames

</td>
<td width="50%" valign="top">

**Contribution snake** — published daily to `output`

<img src="https://raw.githubusercontent.com/yehia-official/yehia-official/output/github-contribution-grid-snake-dark.svg" width="100%" alt="Animated snake eating through the GitHub contribution grid, generated by the Platane snk action and published to the output branch."/>

Generated by `snake.yml` (Platane/snk v3) · 40,515 B on `output`

</td>
</tr>
</table>

**Social cards** — five original covers, 1200×630 each:

<table>
<tr>
<td width="33%"><img src="./assets/project-assessly.svg" width="100%" alt="Assessly cover card — AI-powered academic assessment platform."/><sub><strong>Assessly</strong> · AI assessment</sub></td>
<td width="33%"><img src="./assets/project-ai-creator.svg" width="100%" alt="AI Creator Operating System cover card — automated research-to-content workflow."/><sub><strong>AI Creator OS</strong> · n8n automation</sub></td>
<td width="33%"><img src="./assets/project-opening.svg" width="100%" alt="GDGOC Opening cover card — event registration and ticketing platform."/><sub><strong>GDGOC Opening</strong> · ticketing</sub></td>
</tr>
<tr>
<td width="33%"><img src="./assets/project-mini-tharwat.svg" width="100%" alt="Mini Tharwat cover card — Arabic-first career development platform."/><sub><strong>Mini Tharwat</strong> · Arabic-first HR</sub></td>
<td width="33%"><img src="./assets/project-erd-craft.svg" width="100%" alt="ERD Craft cover card — visual database design workspace."/><sub><strong>ERD Craft</strong> · schema design</sub></td>
<td width="33%"><img src="./assets/profile-hero.svg" width="100%" alt="Profile hero SVG source — dark editorial banner reading I build things that move ideas, with a build-loop card and AI and product cards."/><sub><strong>Hero source</strong> · the SVG behind the GIF</sub></td>
</tr>
</table>

### Products

| # | Product | What it is | Stack | Route |
|---|---|---|---|---|
| 01 | **Assessly** *(formerly Quizzy)* | AI academic assessment — student, teacher and admin roles, timed exams, question banks, AI-assisted import | Next.js · TypeScript · Firebase · Genkit | [quizzy-hxi6.vercel.app](https://quizzy-hxi6.vercel.app) † |
| 02 | **AI Creator OS** | Self-hosted n8n pipeline: research → rank → write → distribute → report | n8n · LLMs · APIs | [Repository](https://github.com/yehia-official/Ai-creator-operating-system) |
| 03 | **GDGOC Opening 2027** | Registration → payment review → QR ticket → event-day check-in, with admin sessions, rate limiting and audit logs | Next.js · TypeScript · PostgreSQL · Drizzle | [opening2027](https://www.gdgcalazhar.com/opening2027) |
| 04 | **Mini Tharwat** | Arabic-first career/HR site wired to an operations dashboard — leads, content, projects, graduate stories | Next.js 16 · React 19 · TypeScript · Drizzle | [mini-tharwat-v2.vercel.app](https://mini-tharwat-v2.vercel.app) |
| 05 | **ERD Craft** | Local-first schema editor plus collaborative workspace: live sync, schema diffs, migration-safety review, server-side AI proposals | Next.js · Supabase · Yjs · Hocuspocus | [erd-craft.vercel.app](https://erd-craft.vercel.app/) · [Source](https://github.com/yehia-official/ERD-Craft) |

<sub>† Could not be reached from the build sandbox; link retained from existing repository docs. All other routes checked 2026-12-20 — details in <a href="#security-scope">Verification Scope</a>.</sub>

---

<a id="story"></a>
## The Complete Story — Zero → Production

<img src="./docs/readme/build-journey.svg" width="100%" alt="Animated timeline drawing itself across six chapters: first commit 25 July 2026 with 15 files, README iteration on 2 August, visual portfolio era on 15 December with pull requests 6, 8, 10, 11 and 12, milestone log on 16 December, pull request 14 merged on 18 December, and head commit f73bcdf on 19 December."/>

**Chapter 1 · 2026-07-25 — Zero → skeleton**

- **Challenge:** start an empty repository with honest community plumbing instead of placeholder widgets.
- **Shipped:** root commit `0295e9f` — 15 files, 1,053 lines: profile README, three automation workflows, funding and issue/PR templates, Code of Conduct, Contributing, Security, Changelog, MIT license. Unverifiable items were marked `TODO`, never faked.

**Chapter 2 · 2026-08-02 — Content iteration**

- **Challenge:** the first draft was structurally right but read like a template.
- **Shipped:** five direct `Update README.md` commits refining positioning before any visual work began.

**Chapter 3 · 2026-12-15 — The visual era + CI gate** *(32 commits, 5 merged PRs)*

- **Challenge:** a profile full of unverified widgets and two workflows failing on every schedule — credibility was leaking.
- **Shipped, in order:**
  - Six original SVG assets — the 1600×500 hero and five social covers — plus a full visual redesign.
  - **PR #6** *(12:18 UTC)* — `validate_profile.py` + `profile-quality.yml`: strict XML, link resolution, section contract. 36 runs since, all green.
  - **Banner pipeline** (commits `0f84fe6` → `9f75def` → `3560f85`) — CairoSVG + Pillow generator, 12-frame quantized GIF, path-filtered workflow with dimension and frame-count assertions.
  - **PR #8** *(12:19 UTC)* — removed the blog-feed workflow after 288 consecutive failed runs.
  - **PR #10** *(12:20 UTC)* — removed the metrics workflow after 158 failed runs (missing `METRICS_TOKEN`).
  - **PR #11** *(14:15 UTC)* — verified engineering-improvements showcase.
  - **PR #12** *(19:06 UTC)* — honest disclosure that ERD Craft's source is private where previously implied public.
  - Same day: **WorkflowGuard v0.5.0** published to npm (22:19 UTC).

**Chapter 4 · 2026-12-16 — The milestone ledger** *(5 commits)*

- **Challenge:** sibling repositories shipped real reliability and security fixes with no consolidated record.
- **Shipped:** profile sections documenting GENO's 504 timeout fixes ([#5](https://github.com/yehia-official/geno/pull/5), [#6](https://github.com/yehia-official/geno/pull/6)), WorkflowGuard's secret-detection fix ([#8](https://github.com/yehia-official/workflowguard/pull/8)) and Python Prep's AI-input bounds ([#8](https://github.com/yehia-official/Python-Prep/pull/8)); **PR #13** opened and closed without merge — superseded rather than force-landed.

**Chapter 5 · 2026-12-18 → 12-19 — Current state**

- **Challenge:** fold two days of corrections into one reviewable change.
- **Shipped:** **PR #14** merged 2026-12-18 22:41 UTC (merge commit `f73bcdf`) — the portfolio refresh that defines today's baseline — plus one direct README correction (`1148678`).

<details>
<summary><strong>Pull-request ledger</strong> — 6 merged, 1 closed</summary>

<br/>

| PR | Title | Branch | State | Merged / closed (UTC) | Impact |
|---|---|---|---|---|---|
| [#6](https://github.com/yehia-official/yehia-official/pull/6) | Add automated validation for profile README assets | `chore/profile-readme-validation` | Merged | 2026-12-15 12:18:11 | Introduced `validate_profile.py` + quality workflow; 36/36 green since |
| [#8](https://github.com/yehia-official/yehia-official/pull/8) | Remove broken scheduled blog-feed workflow | `chore/remove-broken-blog-feed` | Merged | 2026-12-15 12:19:03 | Ended 288 consecutive failed runs |
| [#10](https://github.com/yehia-official/yehia-official/pull/10) | Remove inactive metrics workflow | `chore/remove-broken-metrics` | Merged | 2026-12-15 12:20:48 | Ended 158 failed runs; closed issue #9 |
| [#11](https://github.com/yehia-official/yehia-official/pull/11) | docs: showcase verified engineering improvements | `docs/profile-engineering-showcase` | Merged | 2026-12-15 14:15:55 | Added receipted cross-repo engineering table |
| [#12](https://github.com/yehia-official/yehia-official/pull/12) | docs(profile): clarify private ERD Craft source | `chore/private-source-disclosure` | Merged | 2026-12-15 19:06:56 | Corrected source-availability claims |
| [#13](https://github.com/yehia-official/yehia-official/pull/13) | docs(profile): refresh portfolio and contribution history | `docs/fix-profile-project-links` | Closed | 2026-12-16 10:57:24 | Superseded by #14; not force-landed |
| [#14](https://github.com/yehia-official/yehia-official/pull/14) | docs(profile): refresh portfolio and contribution history | `docs/profile-refresh-20261219` | Merged | 2026-12-18 22:41:18 | Merge commit `f73bcdf` = current `main` head |

<sub>Reproduce: `gh pr list --repo yehia-official/yehia-official --state all`</sub>

</details>

---

<a id="engineering"></a>
## Signature Engineering Deep-Dive

<img src="./docs/readme/feature-showcase.svg" width="100%" alt="Signature engineering strip: source SVG of 7,485 bytes flows through CairoSVG and Pillow rendering with a shared 256-colour palette into a 3,621,976 byte GIF, guarded by a CI-verified check; alongside measured CI benchmarks of 11 seconds validation, 20 seconds banner build and 23 seconds snake render, with 230 of 230 runs green across 36 plus 3 plus 191 runs."/>

The differentiator is a build pipeline for the profile itself: two committed Python programs — `generate_profile_gif.py` and `validate_profile.py` — turn a static page into a continuously verified artifact.

### Measured benchmarks

Medians from real Actions runs, 2026-12-20:

| Stage | Median | Runs | Success |
|---|---|---|---|
| `validate_profile.py` — every push and PR | **11 s** (7–19 s) | 36 | 100% |
| Banner GIF build — path-filtered | **20 s** | 3 | 100% |
| Snake render and publish — daily cron | **23 s** | 191 | 100% |
| **All active workflows combined** | — | **230** | **100%** |

### Pipeline facts

- Source SVG **7,485 B** → output GIF **3,621,976 B**, 1600×500, 12 frames × 120 ms (1.44 s loop)
- One shared 256-colour median-cut palette with Floyd–Steinberg dithering, so cyan, violet and white highlights survive quantization
- Travelling light signals follow cubic-Bézier connectors — no text moves between frames

### Trade-offs

- **Committed artifact vs build-time output.** The ~3.5 MB GIF lives in git inside a ~4.8 MB repository — accepted so the profile renders instantly; an idempotence check (`git diff --cached --quiet`) keeps commit noise at zero when nothing changed.
- **Shared palette vs per-frame palettes.** Slightly more banding, in exchange for colour continuity and a single quantization pass.
- **Path-filtered triggers vs run-everything.** The banner workflow watches exactly three paths — README-only edits never pay the 20 s build.

### Resilience

- **Regression gate:** the generator re-opens its own output and fails unless it is exactly 1600×500 with exactly 12 frames.
- **Blast-radius isolation:** the snake publishes only to `output` (2 files + `.nojekyll`); the GIF job is the sole writer of its artifact; `main` stays hand-authored.
- **PR-before-merge:** validation also runs on `pull_request`, so broken links are caught before review completes.
- **No secrets for the core loop:** quality and banner jobs run on the ephemeral `GITHUB_TOKEN` with least-privilege `permissions`.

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
    EXT["External badge CDNs<br/>shields.io"] -.-> RENDER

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

### Tech stack

| Layer | Technology | Why it is here |
|---|---|---|
| Runtime | **Python 3.12** (3.11+ locally) | The only dependency surface — no `package.json`, no framework |
| Rendering | **CairoSVG + Pillow** (system `libcairo2`) | Deterministic SVG → raster for the banner inside CI |
| Automation | **GitHub Actions** — 3 workflows, least-privilege permissions | Validation, artifact generation, scheduled publishing — no app server exists or is needed |
| Publishing | **Platane/snk** + gh-pages action → `output` | Generated content isolated; `main` stays hand-authored |
| Content | **Markdown + SVG/SMIL** | Zero runtime, zero external fonts in artwork, diffable visuals |
| State | **Git** as the only database | 45 commits, 6 merged PRs — the entire state of the system |

### Key choices

- **Credentials stay server-only.** No `.env`, no stored secrets. Jobs use the ephemeral `GITHUB_TOKEN` scoped by inline `permissions` (`contents: read` for validation, `write` only for artifact jobs). The historical `METRICS_TOKEN` left with the metrics workflow removed in PR #10. No `pull_request_target` anywhere, so fork PRs cannot reach secrets.
- **Artwork lives in `docs/readme/`.** Outside `assets/` means outside the banner workflow's three trigger paths — narrative edits never rebuild the GIF — and outside any bundle, trivially true here because the repository deploys no application.
- **Validation is a contract, not a linter.** `validate_profile.py` enforces existence (links), well-formedness (XML) and identity (three required sections) — the minimal set that keeps a storytelling page honest.

---

<a id="toolkit"></a>
## Toolkit

| Layer | Tools |
|---|---|
| Languages & core | TypeScript · JavaScript · Python · C++ |
| Application engineering | Node.js · React · Next.js (15/16) · Tailwind · Vite |
| Data & delivery | PostgreSQL · Drizzle ORM · Firebase · MongoDB · Vercel · Git/GitHub |
| AI & automation | Google Genkit · n8n · LLM APIs |
| Profile toolchain | Python 3.12 · CairoSVG · Pillow · GitHub Actions · Platane/snk · SMIL SVG |

---

<a id="proof"></a>
## Proof & Real Voices

This repository contains no testimonials, quotes or press mentions — so none are shown. The proof that does exist, in its original form:

| Proof artifact | What it demonstrates | Where |
|---|---|---|
| 230 / 230 green Actions runs | The page validates itself on every change | [Actions history](https://github.com/yehia-official/yehia-official/actions) |
| 6 merged + 1 closed PRs | Dated, reviewable change history | [Ledger above](#story) |
| `@yehia-official/workflowguard@0.5.0` | Real package, published 2026-12-15, 5 versions | [npm registry](https://www.npmjs.com/package/@yehia-official/workflowguard) |
| 49 PRs merged in six sibling repos + 2 upstream | Sustained delivery beyond this profile | ERD Craft (18) · Python Prep (9) · WorkflowGuard (7) · GENO (6) · AI Creator OS (6) · FormPulse (3) · [dial-coder #118](https://github.com/tokenshore/dial-coder/pull/118) · [cartiq #14](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14) |
| `output` branch artifacts | The automation runs daily | 2 snake SVGs (40,515 B each) |

Feedback on any of this work is welcome through the [contact routes below](#work-together) — genuine quotes from collaborators will be added here, with permission, when they exist.

---

<a id="work-together"></a>
## Let's connect

**Have a product idea, an AI initiative, or a role worth filling?**

| You are | What you get | Start here |
|---|---|---|
| **Hiring manager / recruiter** | A verifiable record: 57 merged PRs, CI evidence, architecture docs — reproduce any claim with one `gh` command | [LinkedIn](https://www.linkedin.com/in/yehia-mohammed-1518a1222/) |
| **Client with a product idea** | Full-lifecycle delivery as shown in [Selected work](#selected-work): assessment platforms, ticketing with payments and QR, Arabic-first RTL products, collaborative tools | [Email](mailto:yahiamohammedyup@gmail.com) · [LinkedIn](https://www.linkedin.com/in/yehia-mohammed-1518a1222/) |
| **Company needing AI / automation** | n8n pipelines, LLM-backed features, shippable developer tooling | [WorkflowGuard on npm](https://www.npmjs.com/package/@yehia-official/workflowguard) · [AI Creator OS](https://github.com/yehia-official/Ai-creator-operating-system) · [GENO](https://github.com/yehia-official/geno) |
| **Developer / open-source peer** | Contribution-ready repos: security policies, contributing guides, issue templates, CI | [CONTRIBUTING.md](./CONTRIBUTING.md) · [WorkflowGuard](https://github.com/yehia-official/workflowguard) · [ERD Craft](https://github.com/yehia-official/ERD-Craft) |
| **Arabic-speaking learner** | Practical learning paths in Arabic-first formats | [Python Prep](https://python-prep.netlify.app/) · [GDGC HTML Course](https://gdgc-2026.vercel.app) † |

<div align="center">

[<img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="Connect on LinkedIn"/>](https://www.linkedin.com/in/yehia-mohammed-1518a1222/)
[<img src="https://img.shields.io/badge/Send_an_Email-EA4335?style=for-the-badge&amp;logo=gmail&amp;logoColor=white" alt="Send an email"/>](mailto:yahiamohammedyup@gmail.com)
[<img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="Follow on GitHub"/>](https://github.com/yehia-official)

</div>

---

<a id="security-scope"></a>
## Security, Accessibility & Verification Scope

### Controls implemented

| # | Control | Evidence |
|---|---|---|
| 1 | Least-privilege workflow permissions — `read` for validation, `write` only for artifact jobs | `permissions:` blocks in all three workflows |
| 2 | No `pull_request_target` — fork PRs run read-only, with no secret access | `.github/workflows/*.yml` |
| 3 | Path-filtered triggers — banner rebuilds watch exactly three paths | `on.push.paths` in `profile-banner-gif.yml` |
| 4 | Path-escape rejection — references resolving outside the repo root fail CI | `validate_profile.py` |
| 5 | Strict XML gate on every SVG in `assets/` and `docs/readme/` | `ET.parse` in validator |
| 6 | No stored secrets — only the ephemeral `GITHUB_TOKEN` | workflows · `SECURITY.md` |
| 7 | Disclosure-first policy — private reporting via Security Advisories, MIT, Contributor Covenant, issue/PR templates | `SECURITY.md` · `CODE_OF_CONDUCT.md` |
| 8 | Generated-content isolation — snake publishes only to `output` | workflow configs |

### Accessibility

- Every SVG carries `role="img"`, `aria-label` and `<title>`; all `<img>` tags have descriptive `alt` text.
- Zero external fonts or images inside artwork — system stacks only (`system-ui` / `ui-monospace`).
- Semantic headings, `<details>` for long ledgers, and text-first metrics tables — numbers are never encoded in images alone.
- Brand contrast: `#F4F7FB` on `#080D17` (≈17:1), `#C2CEDD` on `#0B1420` (≈11:1).

### Not verified in this session

1. **No headless browser in this sandbox** — live rendering of the five new SVGs on github.com was not visually confirmed. They passed strict-XML parsing with correct dimensions, roles and animation counts, but visual QA remains a human step.
2. **`generate_profile_gif.py` was not re-run locally** — Pillow/CairoSVG are not installed here. Correctness rests on the workflow's own history (3/3 green) and its in-script assertions.
3. **External CDNs unreachable from this sandbox:** shields.io badge images, `raw.githubusercontent.com`, skillicons, github-readme-stats, komarev. The three GitHub-native workflow badges were confirmed HTTP 200; the snake SVG's existence was confirmed via the GitHub API.
4. **Two URLs not re-confirmed:** `quizzy-hxi6.vercel.app` and `gdgc-2026.vercel.app` failed to load from this environment — marked † above and retained from existing docs.
5. **No CodeQL, secret scanning or Dependabot** is configured for this repository — no badge claims otherwise.
6. **Known documentation drift:** `SECURITY.md` still lists `METRICS_TOKEN` for the removed metrics workflow, and `CONTRIBUTING.md` still names the two workflows deleted in PRs #8 and #10. Recorded here so neither is mistaken for current state.
7. **No claim on this page** includes user counts, revenue, uptime, testimonials, launch dates or performance percentages.

---

<a id="developer-guide"></a>
<details>
<summary><strong>Developer Guide &amp; Deployment</strong></summary>

<br/>

### Prerequisites

| Requirement | Notes |
|---|---|
| Git | any recent version |
| Python | 3.12 in CI, 3.11+ locally |
| Pillow + CairoSVG | `python -m pip install Pillow CairoSVG` — only for regenerating the banner |
| `libcairo2` | `sudo apt-get install -y libcairo2` (CI installs it too) |
| Node.js / npm | not required — no `package.json` |
| Database | none — no migrations to run |

### Environment

| Variable | Required? | Notes |
|---|---|---|
| *(none)* | — | No `.env` exists or is needed; `.gitignore` blocks them defensively |
| `GITHUB_TOKEN` | automatic | Provided by Actions with least-privilege permissions |
| `METRICS_TOKEN` | not used anymore | Belonged to `metrics.yml`, removed in [PR #10](https://github.com/yehia-official/yehia-official/pull/10) |

### Run and verify

```bash
# Clone
git clone https://github.com/yehia-official/yehia-official.git && cd yehia-official

# Validate the page exactly as CI does (no extra deps)
python3 scripts/validate_profile.py

# Strict-XML check for the narrative artwork
python3 -c "import xml.etree.ElementTree as ET, pathlib; [ET.parse(p) for p in pathlib.Path('docs/readme').glob('*.svg')]; print('all well-formed')"

# Regenerate the banner GIF (optional; needs Pillow + CairoSVG + libcairo2)
python3 scripts/generate_profile_gif.py

# Reproduce the headline numbers
git rev-list --count main                                          # 45 commits
gh pr list --repo yehia-official/yehia-official --state merged     # 6 merged PRs
gh run list --repo yehia-official/yehia-official --limit 100       # green runs
```

**Deployment:** push to `main` (or open a PR) → quality workflow validates → merge only on green → banner workflow rebuilds the GIF only if one of its three paths changed → snake workflow republishes `output` daily at 00:00 UTC. No server, no build step, no hosting bill — GitHub renders `README.md`.

### CI workflows

| Workflow | Trigger | Permissions | Does |
|---|---|---|---|
| `profile-quality.yml` | `push` + `pull_request` → `main` | `contents: read` | Runs `validate_profile.py` on Python 3.12 |
| `profile-banner-gif.yml` | `push` → `main`, 3 paths | `contents: write` | Regenerates and commits the GIF only when changed |
| `snake.yml` | `cron 0 0 * * *`, `push`, `workflow_dispatch` | `contents: write` | Renders snakes → publishes `output` |

### Repository tree

```
yehia-official/
├── .github/
│   ├── FUNDING.yml                  # all platforms commented — no active funding links
│   ├── ISSUE_TEMPLATE/              # bug_report.md · feature_request.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/                   # profile-quality · profile-banner-gif · snake
├── assets/                          # profile-hero.svg + .gif · 5 social covers · README
├── docs/readme/                     # 5 SMIL narrative SVGs
├── scripts/
│   ├── generate_profile_gif.py      # CairoSVG + Pillow banner pipeline
│   └── validate_profile.py          # links + XML + section contract
├── CHANGELOG.md · CODE_OF_CONDUCT.md · CONTRIBUTING.md
├── LICENSE (MIT) · README.md · SECURITY.md · .gitignore
```

</details>

---

<a id="authenticity"></a>
## Content Authenticity & License

**Authenticity.** Every figure was derived on 2026-12-20 from `git log`, the GitHub API, the npm registry or the working tree, and each table names its source. Anything not independently re-audited is labelled. Testimonials: none exist here, none shown. `FUNDING.yml` has every platform commented out — no sponsor links are active, by design.

**License.** [MIT](./LICENSE) — © 2026 Yehia Mohammed. Use, fork and remix freely with attribution retained.

**Policy.** Report vulnerabilities privately via [SECURITY.md](./SECURITY.md) (GitHub Security Advisories, never a public issue). Community participation follows the [Code of Conduct](./CODE_OF_CONDUCT.md); contributions are welcome under [CONTRIBUTING.md](./CONTRIBUTING.md).

<br/>

<img src="./docs/readme/footer-wave.svg" width="100%" alt="Closing banner: built in the open, every number verified against this repository, Yehia Mohammed, MIT license, audited 2026-12-20, no claim without a receipt."/>

<div align="center">
<sub>استمتع بالرحلة 🚀 · <a href="https://github.com/yehia-official/yehia-official">Source of every claim on this page</a></sub>
</div>
