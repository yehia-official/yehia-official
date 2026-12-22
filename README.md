<div align="center">

<img src="./assets/profile-hero.gif" width="100%" alt="Yehia Mohammed — Software Engineer and AI Product Builder."/>

<h1>Yehia Mohammed</h1>

### Software Engineer · AI Product Builder

**I build software products, developer tools, and applied-AI systems that turn complex workflows into useful, dependable experiences.**

<p>
<a href="https://yehiaofficial0.vercel.app/"><img src="https://img.shields.io/badge/PORTFOLIO-Explore%20my%20work-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/LINKEDIN-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/EMAIL-Get%20in%20touch-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</p>

<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml/badge.svg" alt="Profile quality checks"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=flat-square&logo=npm" alt="WorkflowGuard npm version"/></a>

</div>

---

## What I work on

I enjoy the full engineering path: understanding a problem, designing the system, building the product, validating its behavior, and improving it after release.

| Focus | What that means in practice |
|---|---|
| **Product engineering** | Full-stack applications, APIs, data models, authentication, access control, and collaborative product workflows. |
| **Applied AI** | LLM-powered features, structured model outputs, AI-assisted learning, and workflow automation. |
| **Engineering quality** | Clear API contracts, safe input handling, security checks, regression tests, and CI pipelines. |

I'm especially interested in **AI in Education**: building learning experiences where AI supports explanation, practice, and feedback without replacing the learner's own thinking.

## Selected work

Three projects best represent the kind of problems I like to solve.

### 01 · ERD Craft
**Visual database design and collaborative schema workspace**

<a href="https://erd-craft.vercel.app/"><img src="./assets/project-erd-craft.svg" width="100%" alt="ERD Craft — visual database design workspace"/></a>

A database-design product with two workflows: a no-account browser editor for visual modelling and SQL import/export, plus an authenticated collaborative workspace.

- Validated schema editing, SQL tooling, and migration-safety review.
- Supabase-backed access control and server-side AI schema proposals.
- Yjs and Hocuspocus real-time collaboration.

**Stack:** Next.js · React · TypeScript · Supabase · Yjs · Hocuspocus

[Open the product](https://erd-craft.vercel.app/) · [Read the code](https://github.com/yehia-official/ERD-Craft)

---

### 02 · WorkflowGuard
**An open-source preflight validator for n8n workflows**

A published, dependency-free Node.js CLI and GitHub Action that checks exported workflow JSON before it reaches review, import, or deployment.

- Validates workflow structure and connection graphs.
- Flags likely hardcoded secrets without printing their values.
- Audits risky HTTP Request settings and literal references to missing or renamed nodes.
- Produces actionable diagnostics with stable rule codes, JSON paths, and text, JSON, or SARIF output.

**Stack:** Node.js · JavaScript · CLI tooling · GitHub Actions

```bash
npm install --global @yehia-official/workflowguard
```

[GitHub repository](https://github.com/yehia-official/workflowguard) · [npm package](https://www.npmjs.com/package/@yehia-official/workflowguard)

---

### 03 · Python Prep
**A bilingual Python learning platform with AI-assisted guidance**

A structured learning experience built around lessons, code examples, interactive quizzes, and feedback that helps learners decide what to review next.

- 45 lessons across beginner, intermediate, and advanced stages.
- Arabic and English learning experiences.
- AI-assisted code explanations and study-pace feedback.

The code-output preview is AI-generated guidance, not execution in a sandboxed Python runtime.

**Stack:** Next.js · React · TypeScript · Google Genkit

[Try the learning platform](https://python-prep.netlify.app/) · [Read the code](https://github.com/yehia-official/Python-Prep)

## More engineering work

| Project | Engineering focus |
|---|---|
| **AI Creator Operating System** | A configurable, self-hosted n8n pipeline with 40 documented modules, nine research sources, multi-format content generation, storage integrations, and operational reporting. [Source](https://github.com/yehia-official/Ai-creator-operating-system) |
| **GENO** | A Node.js/Express API boundary for an AI automation advisor. Keeps provider credentials server-side, validates model output against a structured contract, and handles upstream failures predictably. [Source](https://github.com/yehia-official/geno) |

## Engineering evidence

I aim to make the important parts of engineering visible in code and tests—not just in project descriptions.

- **API reliability:** Fixed timeout and aborted-response handling in GENO, with integration regression tests. [PR #5](https://github.com/yehia-official/geno/pull/5) · [PR #6](https://github.com/yehia-official/geno/pull/6)
- **Schema integrity:** Improved ERD Craft schema workflows, migration-safety review, collaboration, and responsive browser coverage. [PR #6](https://github.com/yehia-official/ERD-Craft/pull/6) · [PR #11](https://github.com/yehia-official/ERD-Craft/pull/11) · [PR #14](https://github.com/yehia-official/ERD-Craft/pull/14) · [PR #17](https://github.com/yehia-official/ERD-Craft/pull/17)
- **Server security:** Hardened FormPulse static-file handling against traversal and symlink escapes, backed by seven regression tests. [PR #1](https://github.com/yehia-official/FormPulse/pull/1)
- **AI input validation:** Added server-side bounds and validation for AI-assisted code and quiz feedback in Python Prep. [PR #8](https://github.com/yehia-official/Python-Prep/pull/8)
- **Workflow security:** Fixed a secret-detection blind spot in WorkflowGuard and added regression coverage that keeps detected values redacted. [PR #8](https://github.com/yehia-official/workflowguard/pull/8)

## Open-source contributions

Merged contributions to projects maintained by other teams:

- **Dial Coder:** Added default discovery for both `DIAL.md` and `AGENTS.md`, with ordered precedence, tests, and documentation. [PR #118 — merged](https://github.com/tokenshore/dial-coder/pull/118)
- **CartIQ TypeScript SDK:** Added smoke tests for the built SDK on Bun and Deno and documented the runtimes covered by CI. [PR #14 — merged](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14)

## Technical toolkit

**Languages:** TypeScript · JavaScript · Python · C++

**Application engineering:** React · Next.js · Node.js · Express

**Data and infrastructure:** PostgreSQL · Supabase · MongoDB · Drizzle · Vercel · GitHub Actions

**AI and automation:** LLM APIs · Google Genkit · n8n · workflow design

## Let's connect

I'm interested in thoughtful engineering, useful AI products, and teams that care about building software people can rely on.

<div align="center">

<a href="https://yehiaofficial0.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Explore%20my%20work-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/Email-yahiamohammedyup%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>

<br/><br/>

<img src="./docs/readme/footer-wave.svg" width="100%" alt="Yehia Mohammed — building useful things with curiosity and care."/>

</div>
