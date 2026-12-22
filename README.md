<div align="center">

<img src="./assets/profile-hero.gif" width="100%" alt="Yehia Mohammed — Software Engineer and AI Product Builder."/>

<br/>

<p align="center"><strong>Product engineering · Applied AI · Dependable systems</strong></p>

<a href="https://yehiaofficial0.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/Email-Let's_talk-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>

<br/><br/>

<a href="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml"><img src="https://github.com/yehia-official/yehia-official/actions/workflows/profile-quality.yml/badge.svg" alt="Profile quality checks"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=flat-square" alt="WorkflowGuard npm version"/></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-9C8BFF?style=flat-square" alt="MIT License"/></a>

<br/><br/>

<img src="https://img.shields.io/github/followers/yehia-official?style=flat-square&logo=github&label=FOLLOWERS&color=72E4FF" alt="GitHub followers"/>
<img src="https://img.shields.io/github/stars/yehia-official?style=flat-square&logo=github&label=STARS&color=9C8BFF" alt="GitHub stars"/>
<img src="https://komarev.com/ghpvc/?username=yehia-official&style=flat-square&color=263855&label=PROFILE+VIEWS" alt="Profile views"/>

</div>

---

<div align="center">

[ **Who I am** ](#who-i-am)　·　[ **Selected Work** ](#selected-work)　·　[ **Engineering** ](#engineering-work-with-evidence)　·　[ **Open Source** ](#open-source-contributions)　·　[ **Toolkit** ](#toolkit)　·　[ **Connect** ](#lets-connect)

</div>

## Who I am

I'm a **Software Engineer and AI Product Builder** working where product engineering, applied AI, and reliable systems meet.

I take products from problem framing and architecture through implementation, data and API design, AI integration, testing, and release. I care about what happens beyond the happy path: clear contracts, safe defaults, useful diagnostics, predictable failures, and systems people can maintain.

I build across three connected areas:

- **Software products** — full-stack applications, APIs, database modelling, authentication, access control, and collaboration.
- **Applied AI** — LLM-backed product features, structured model outputs, research automation, and AI-assisted learning experiences.
- **Developer infrastructure** — CLI tools, workflow automation, validation, security checks, test suites, and CI.

My particular interest is **AI in Education**: using AI to support understanding, practice, and feedback while keeping learning outcomes—not automation for its own sake—at the centre.

## Engineering work, with evidence

I try to make engineering decisions visible in the implementation and verifiable in tests.

| Engineering challenge | What I built or improved |
|---|---|
| **AI boundaries and API reliability** | GENO keeps provider credentials server-side, validates generated plans against a response contract, and applies input and request controls. I also fixed timeout and aborted-response handling so the API returns its documented `504` behavior, with integration regression tests. [PR #5](https://github.com/yehia-official/geno/pull/5) · [PR #6](https://github.com/yehia-official/geno/pull/6) |
| **Workflow safety** | WorkflowGuard checks n8n structure and connection graphs, risky HTTP settings, literal references to missing nodes, and likely hardcoded secrets—without printing detected values. [PR #8](https://github.com/yehia-official/workflowguard/pull/8) |
| **Schema integrity** | ERD Craft gained validated schema workflows, schema diffs, migration-safety review, collaboration improvements, and browser regression coverage. [PR #6](https://github.com/yehia-official/ERD-Craft/pull/6) · [PR #11](https://github.com/yehia-official/ERD-Craft/pull/11) · [PR #14](https://github.com/yehia-official/ERD-Craft/pull/14) · [PR #17](https://github.com/yehia-official/ERD-Craft/pull/17) |
| **AI-assisted learning validation** | Python Prep added server-side bounds and validation for AI-assisted code and quiz feedback, with regression coverage. [PR #8](https://github.com/yehia-official/Python-Prep/pull/8) |
| **Safer file serving** | FormPulse now rejects traversal paths and symlink escapes, backed by seven security regression tests and Node.js 22/24 CI. [PR #1](https://github.com/yehia-official/FormPulse/pull/1) |

## Featured open-source tool

<div align="center">

<a href="https://github.com/yehia-official/workflowguard"><img src="https://raw.githubusercontent.com/yehia-official/workflowguard/main/assets/workflowguard-logo.svg" width="96" alt="WorkflowGuard logo"/></a>

# <a href="https://github.com/yehia-official/workflowguard">WorkflowGuard</a>

**n8n Workflow Validator · Node.js CLI · GitHub Action**

</div>

A workflow can be valid JSON and still be unsafe to ship.

**WorkflowGuard** is a published, dependency-free preflight validator for exported n8n workflow JSON. It complements the normal n8n editing and import process by checking issues that are useful to catch before review, import, or deployment: malformed structure, broken connection graphs, likely hardcoded secrets, risky HTTP Request settings, and literal references to renamed or deleted nodes.

Findings include stable rule codes, JSON paths, severity, and actionable next steps, with text, JSON, and SARIF reporting. Detected secret values are never printed. Run it as a CLI, use its Node.js API, or add it to GitHub Actions.
<div align="center">

<a href="https://github.com/yehia-official/workflowguard"><img src="https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github&logoColor=white" alt="WorkflowGuard source"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=for-the-badge&logo=npm&logoColor=white" alt="WorkflowGuard on npm"/></a>
<a href="https://github.com/yehia-official/workflowguard/actions"><img src="https://img.shields.io/badge/CI-GitHub_Actions-2ea44f?style=for-the-badge&logo=githubactions&logoColor=white" alt="WorkflowGuard CI"/></a>

```bash
npm install --global @yehia-official/workflowguard
```

[Repository](https://github.com/yehia-official/workflowguard) · [npm package](https://www.npmjs.com/package/@yehia-official/workflowguard) · [GitHub Action](https://github.com/yehia-official/workflowguard#github-action)

</div>

## Selected work

A selection of products and engineering work across database design, AI automation, learning technology, and developer tooling. I care about the system behind a product — not only the interface a user sees.

<table>
<tr>
<td width="50%" valign="top">

<a href="https://erd-craft.vercel.app/"><img src="./assets/project-erd-craft.svg" width="100%" alt="ERD Craft — visual database design workspace"/></a>

### ERD Craft

**Visual Database Design & Collaborative Schema Workspace**

A database-design product with two workflows: a no-account browser editor for visual modelling and SQL import/export, plus an authenticated collaborative workspace. The modern platform combines validated schema editing, Supabase-backed access control, server-side AI schema proposals, and Yjs/Hocuspocus real-time collaboration.

`Next.js` `React` `TypeScript` `Supabase` `Yjs` `Hocuspocus`

[Explore ERD Craft](https://erd-craft.vercel.app/) · [Source code](https://github.com/yehia-official/ERD-Craft)

</td>
<td width="50%" valign="top">

<a href="https://github.com/yehia-official/Ai-creator-operating-system"><img src="./assets/project-ai-creator.svg" width="100%" alt="AI Creator Operating System — automated research-to-content workflow"/></a>

### AI Creator Operating System

**Research-to-Content Automation**

A configurable, self-hosted n8n workflow template. It collects signals from nine research sources, ranks and selects one opportunity per run, generates a nine-format content pack, and routes outputs to connected storage and reporting tools. It is designed to be configured and operated by its owner—not a hosted SaaS or hands-off publishing service.

`n8n` `LLMs` `APIs` `Automation`

[Explore source and architecture](https://github.com/yehia-official/Ai-creator-operating-system)

</td>
</tr>
</table>

| Project | What it is | Links |
|---|---|---|
| **Python Prep** | A bilingual Python learning experience with a 45-lesson curriculum across three stages, interactive quizzes, code examples, and AI-assisted explanations and pacing feedback. Its AI code-output preview is guidance, not sandboxed Python execution. | [GitHub](https://github.com/yehia-official/Python-Prep) · [Live demo](https://python-prep.netlify.app/) |
| **GENO** | A Node.js/Express API boundary for an AI automation advisor. It keeps Anthropic credentials server-side, applies request controls, validates model output against a structured contract, and returns predictable API errors. It is the backend service—not an automation runner. | [GitHub](https://github.com/yehia-official/geno) |
| **FormPulse** | A client-intake portal prototype with branded questionnaires, a demo admin dashboard, and a hardened local static server. Demo data only; no production authentication or persistence. | [GitHub](https://github.com/yehia-official/FormPulse) |
| **AI Agent Developer Roadmap 2026** | A project-based learning path covering LLMs, RAG, agent frameworks, MCP, production concerns, and portfolio work. | [GitHub](https://github.com/yehia-official/Ai-agent-developer-roadmap-2026) |

## Open-source contributions

I also contribute targeted fixes and improvements to projects maintained by other teams. These contributions have been merged into their upstream repositories.

| Project | Contribution |
|---|---|
| [Dial Coder](https://github.com/tokenshore/dial-coder) | Added default discovery for both `DIAL.md` and `AGENTS.md`, preserved ordered precedence, and covered the behavior with tests and documentation. [PR #118 — merged](https://github.com/tokenshore/dial-coder/pull/118) |
| [CartIQ TypeScript SDK](https://github.com/cartiq-ai/cartiq-sdk-ts) | Added smoke tests for the built SDK on Bun and Deno, and documented exactly which runtimes CI verifies. [PR #14 — merged](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14) |

## Toolkit

<div align="center">

**Languages & Core Engineering**

<img src="https://skillicons.dev/icons?i=ts,js,py,cpp&theme=dark" alt="TypeScript, JavaScript, Python and C++"/>

**Application Engineering**

<img src="https://skillicons.dev/icons?i=nodejs,react,nextjs,tailwind,vite&theme=dark" alt="Node.js, React, Next.js, Tailwind CSS and Vite"/>

**Data, Infrastructure & Delivery**

<img src="https://skillicons.dev/icons?i=postgres,supabase,firebase,mongodb,vercel,git,github&theme=dark" alt="PostgreSQL, Supabase, Firebase, MongoDB, Vercel and GitHub"/>

<br/>

<img src="https://img.shields.io/badge/AI-Google%20Genkit-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Genkit"/>
<img src="https://img.shields.io/badge/Automation-n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"/>
<img src="https://img.shields.io/badge/ORM-Drizzle-C5F74F?style=for-the-badge" alt="Drizzle ORM"/>

</div>

## GitHub activity

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=yehia-official&show_icons=true&hide_border=true&include_all_commits=true&rank_icon=github&bg_color=0B1020&title_color=72E4FF&text_color=C8D4E8&icon_color=9C8BFF" alt="GitHub statistics"/>
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=yehia-official&layout=compact&hide_border=true&bg_color=0B1020&title_color=72E4FF&text_color=C8D4E8" alt="Most used programming languages"/>

<br/>

<img src="https://raw.githubusercontent.com/yehia-official/yehia-official/output/github-contribution-grid-snake-dark.svg" width="100%" alt="GitHub contribution graph animation"/>

</div>

## Let's connect

<div align="center">

**Have a product idea, an AI initiative, or a project worth building?**

I'm always glad to connect with people who care about thoughtful engineering, useful AI, and technology that helps people learn and work better.

<a href="https://yehiaofficial0.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Explore_my_work-111827?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/Send_an_Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>

<br/><br/>

<img src="./docs/readme/footer-wave.svg" width="100%" alt="Yehia Mohammed — building useful things with curiosity and care."/>

<sub>استمتع بالرحلة 🚀</sub>

</div>
