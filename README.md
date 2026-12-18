<div align="center">

<img src="./assets/profile-hero.gif" width="100%" alt="Yehia Mohammed — Software Engineer, AI Product Builder and Tech Educator"/>

<br/>

<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/Email-Let's_talk-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
<a href="https://github.com/yehia-official"><img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>

<br/><br/>

<img src="https://img.shields.io/github/followers/yehia-official?style=flat-square&logo=github&label=FOLLOWERS&color=72E4FF" alt="GitHub followers"/>
<img src="https://img.shields.io/github/stars/yehia-official?style=flat-square&logo=github&label=STARS&color=9C8BFF" alt="GitHub stars"/>
<img src="https://komarev.com/ghpvc/?username=yehia-official&style=flat-square&color=263855&label=PROFILE+VIEWS" alt="Profile views"/>

</div>

---

<div align="center">

[ **Engineering Focus** ](#who-i-am)　·　[ **Selected Work** ](#selected-work)　·　[ **Toolkit** ](#toolkit)　·　[ **GitHub Activity** ](#github-activity)　·　[ **Connect** ](#lets-connect)

</div>

## Who I am

I'm a **Software Engineer and AI Product Builder** focused on turning real problems into useful, dependable software.

I enjoy working across the full product lifecycle: understanding the problem, shaping the system, building the application and its data layer, integrating AI where it adds value, and improving the product after it ships.

My work brings together **software engineering, AI-powered products, developer tools, automation, and technical education**.

- **Software engineering** — Full-stack applications, APIs, data modelling, authentication, access control, and product workflows using TypeScript, JavaScript, Python, Node.js, Next.js, PostgreSQL, and Firebase.
- **AI product building** — Practical LLM-powered features, AI-assisted workflows, and automation using Google Genkit, n8n, and APIs.
- **Engineering quality** — Automated tests, input and schema validation, security hardening, CI pipelines, and maintainable documentation.
- **Community & education** — Technical Leader at **GDG on Campus Al-Azhar** and Co-founder of **Spark AI Bootcamp**, focused on practical AI learning for Arabic-speaking students.

## Recent engineering milestones

My latest work has focused on making the products easier to understand, evaluate, adopt, and maintain — not just adding more features.

| Focus | What changed |
|---|---|
| **Architecture-first project documentation** | Refreshed six flagship open-source repositories with project-specific animated architecture visuals, Mermaid system and workflow diagrams, practical setup and usage guidance, and clearer scope boundaries: [WorkflowGuard](https://github.com/yehia-official/workflowguard), [CartIQ SDK](https://github.com/yehia-official/cartiq-sdk-ts), [AI Creator Operating System](https://github.com/yehia-official/Ai-creator-operating-system), [GENO](https://github.com/yehia-official/geno), [Python Prep](https://github.com/yehia-official/Python-Prep), and [ERD Craft](https://github.com/yehia-official/ERD-Craft). |
| **Security and contributor readiness** | Added project-specific `SECURITY.md` and `CONTRIBUTING.md` guidance to CartIQ SDK, GENO, Python Prep, and ERD Craft, and added a tailored security-reporting policy to AI Creator Operating System. |
| **WorkflowGuard v0.5.0 + security hardening** | Published the dependency-free n8n workflow preflight validator and later fixed a secret-detection blind spot involving hardcoded tokens beside n8n expressions. Added regression coverage that verifies secret values stay redacted; CI passed on Node.js 22, 24, and 26. [Security fix](https://github.com/yehia-official/workflowguard/pull/8). |
| **GENO API reliability** | Fixed upstream timeout classification so timeouts during response-body reads and aborted fetches return the documented `504` response instead of a misleading `502`. Added integration regression tests; all Node.js 22/24/26 CI jobs passed. [Body timeout fix](https://github.com/yehia-official/geno/pull/5) · [Fetch abort fix](https://github.com/yehia-official/geno/pull/6). |
| **Python Prep AI input validation** | Added shared server-side guards for AI-assisted code and quiz feedback: a 12,000-character code limit, bounded quiz scores, supported pacing values, and lesson-title validation. Added editor feedback and regression tests; curriculum checks, AI-input tests, TypeScript, production build, and route smoke tests all passed. [PR #8](https://github.com/yehia-official/Python-Prep/pull/8). |
| **What comes next** | Moving WorkflowGuard toward external validation with independent n8n builders, so real-world feedback—not assumptions—guides the next improvements. No user-adoption numbers are claimed yet. |

---

## Featured open-source tool

<div align="center">

<a href="https://github.com/yehia-official/workflowguard"><strong>WorkflowGuard</strong></a>

**n8n Workflow Validator · Node.js CLI · GitHub Action**

A lightweight, dependency-free tool that checks exported n8n workflows before import or deployment. It validates workflow structure and connection graphs, detects likely hardcoded secrets without exposing values, audits risky HTTP Request settings, and flags literal expression references to nodes that were deleted or renamed.

<a href="https://github.com/yehia-official/workflowguard"><img src="https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github&logoColor=white" alt="WorkflowGuard source"/></a>
<a href="https://www.npmjs.com/package/@yehia-official/workflowguard"><img src="https://img.shields.io/npm/v/@yehia-official/workflowguard?style=for-the-badge&logo=npm&logoColor=white" alt="WorkflowGuard on npm"/></a>
<a href="https://github.com/yehia-official/workflowguard/actions"><img src="https://img.shields.io/badge/CI-Node.js%2022%20%7C%2024%20%7C%2026-2ea44f?style=for-the-badge&logo=githubactions&logoColor=white" alt="WorkflowGuard CI"/></a>

`npm install --global @yehia-official/workflowguard`

[Repository](https://github.com/yehia-official/workflowguard) · [npm package](https://www.npmjs.com/package/@yehia-official/workflowguard) · [GitHub Action](https://github.com/yehia-official/workflowguard#github-action)

</div>

## Selected work

A selection of products and engineering work across AI-powered applications, operational systems, automation, and developer tools. I care about the complete system behind a product — not just the screen a user sees.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://quizzy-hxi6.vercel.app">
<img src="./assets/project-assessly.svg" width="100%" alt="Assessly — AI-powered academic assessment platform"/>
</a>
<h3>01 / Assessly <sub>(formerly Quizzy)</sub></h3>
<p><strong>AI-Powered Assessment Platform</strong></p>
<p>An academic assessment product with dedicated student, teacher, and admin experiences — from creating and scheduling exams to taking assessments and reviewing results.</p>
<p><code>Next.js</code> <code>TypeScript</code> <code>Firebase</code> <code>Google Genkit</code></p>
<p><strong>Engineering details:</strong> role-based access, timed exams, question banks, progress saving, analytics, and AI-assisted question importing.</p>
<p><a href="https://quizzy-hxi6.vercel.app"><strong>↗ Open application</strong></a>　·　<sub>Source code: private</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/yehia-official/Ai-creator-operating-system">
<img src="./assets/project-ai-creator.svg" width="100%" alt="AI Creator Operating System — automated content workflow"/>
</a>
<h3>02 / AI Creator Operating System</h3>
<p><strong>Automated Research-to-Content Workflow</strong></p>
<p>A self-hosted n8n system that finds content opportunities, ranks them with AI, generates a multi-format content pack, distributes outputs, and reports workflow health.</p>
<p><code>n8n</code> <code>LLMs</code> <code>APIs</code> <code>Automation</code></p>
<p><strong>Pipeline:</strong> 9 research sources, 40 workflow modules, 9 content formats, and 6 storage destinations.</p>
<p><a href="https://github.com/yehia-official/Ai-creator-operating-system"><strong>↗ Explore source &amp; architecture</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://www.gdgcalazhar.com/opening2027">
<img src="./assets/project-opening.svg" width="100%" alt="GDGOC Opening — event registration and ticketing platform"/>
</a>
<h3>03 / GDGOC Opening 2027</h3>
<p><strong>Event Registration &amp; Ticketing Platform</strong></p>
<p>Built for the GDG on Campus Al-Azhar opening event. Covers the attendee journey from registration and payment review to QR ticket delivery and event-day check-in.</p>
<p><code>Next.js</code> <code>TypeScript</code> <code>PostgreSQL</code> <code>Drizzle</code></p>
<p><strong>Engineering details:</strong> protected admin sessions, role-based access, rate limiting, audit logs, payment-proof handling, and a self-test suite with 146 checks.</p>
<p><a href="https://www.gdgcalazhar.com/opening2027"><strong>↗ Explore live platform</strong></a>　·　<sub>Source code: private</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://mini-tharwat-v2.vercel.app">
<img src="./assets/project-mini-tharwat.svg" width="100%" alt="Mini Tharwat — career development business platform"/>
</a>
<h3>04 / Mini Tharwat</h3>
<p><strong>Career Development &amp; HR Platform</strong></p>
<p>A bilingual, Arabic-first company website connected to an operations dashboard for programmes, applications, inquiries, services, projects, and graduate stories.</p>
<p><code>Next.js 16</code> <code>React 19</code> <code>TypeScript</code> <code>PostgreSQL</code> <code>Drizzle</code></p>
<p><strong>Engineering details:</strong> RTL experience, role-based dashboard permissions, lead management, content management, and optional notifications.</p>
<p><a href="https://mini-tharwat-v2.vercel.app"><strong>↗ Visit live website</strong></a>　·　<sub>Source code: private</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://erd-craft.vercel.app/">
<img src="./assets/project-erd-craft.svg" width="100%" alt="ERD Craft — visual database designer"/>
</a>
<h3>05 / ERD Craft</h3>
<p><strong>Visual Database Design & Collaborative Schema Workspace</strong></p>
<p>A database-design product with two connected experiences: a local-first browser editor for quick schema work, and a modern collaborative workspace with project accounts, live schema sync, validated editing, and server-side AI schema proposals.</p>
<p><code>Next.js</code> <code>React</code> <code>TypeScript</code> <code>Supabase</code> <code>Yjs</code> <code>Hocuspocus</code> <code>HTML/CSS/JavaScript</code></p>
<p><strong>Engineering details:</strong> SQL import/export, explicit relationship-column mapping, schema health checks, Data Explorer, visual schema diffs, migration safety review, and responsive browser regression coverage.</p>
<p><a href="https://erd-craft.vercel.app/"><strong>↗ Explore ERD Craft</strong></a>　·　<a href="https://github.com/yehia-official/ERD-Craft"><strong>↗ Open-source repository</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>Beyond the code</h3>
<p><strong>Community, learning, and product thinking</strong></p>
<p>I also work on making technology easier to understand and more practical to apply — through GDG on Campus Al-Azhar and Spark AI Bootcamp.</p>
<p>That means building learning experiences, helping teams move from an idea to execution, and sharing what I learn along the way.</p>
<p><a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><strong>↗ More about my work</strong></a></p>
</td>
</tr>
</table>


## Open-source projects & additional work

These public repositories show different parts of my engineering work — from developer tooling and typed APIs to AI automation, learning products, and visual database design.

| Project | What it is |
|---|---|
| [WorkflowGuard](https://github.com/yehia-official/workflowguard) | An n8n workflow preflight validator with a Node.js CLI and GitHub Action. Checks workflow structure, connection graphs, likely hardcoded secrets, risky HTTP settings, and literal node references. |
| [CartIQ TypeScript SDK](https://github.com/cartiq-ai/cartiq-sdk-ts) | Upstream TypeScript SDK for the CartIQ market API. I contributed Bun and Deno runtime smoke tests and precise runtime-support documentation through [upstream PR #14](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14). |
| [AI Creator Operating System](https://github.com/yehia-official/Ai-creator-operating-system) | A self-hosted n8n workflow that researches opportunities, ranks them with AI, generates multi-format content, distributes outputs, and reports workflow health. |
| [GENO](https://github.com/yehia-official/geno) | An AI-assisted automation-planning API that turns business-process descriptions into structured n8n-style workflow plans. |
| [Python Prep](https://github.com/yehia-official/Python-Prep) · [Live demo](https://python-prep.netlify.app/) | A bilingual Python learning platform with 45 lessons, quizzes, curriculum validation, and AI-assisted learning feedback. |
| [ERD Craft](https://github.com/yehia-official/ERD-Craft) | A visual database-design product combining a local-first editor with a collaborative Next.js workspace, validated schema editing, live sync, SQL tooling, schema review, and server-side AI schema proposals. |
| [AI Agent Developer Roadmap 2026](https://github.com/yehia-official/Ai-agent-developer-roadmap-2026) | A 25-stage, project-based learning path covering LLMs, RAG, agent frameworks, MCP, production concerns, and portfolio work. |
| [GDGC HTML Course 2026](https://github.com/yehia-official/GDGC-2026) · [Live course](https://gdgc-2026.vercel.app) | A browser-based HTML course with four parts, a consolidated reference, and practical exercises. |
| [TypeScript Bootcamp](https://github.com/yehia-official/TypeScript-Bootcamp-Elzero) | A structured archive of TypeScript bootcamp assignments and practice. |
| [FormPulse Enterprise Prototype](https://github.com/yehia-official/FormPulse) | A browser-based prototype for branded client intake forms and an admin-style client directory. Its local server has security regression tests; demo data only, with no production authentication or persistence. |



## Engineering improvements in my projects

These are changes made inside repositories I maintain:

| Project | Engineering work |
|---|---|
| [Python Prep](https://github.com/yehia-official/Python-Prep) | Normalized Arabic and English curriculum levels, added curriculum regression validation, enforced TypeScript-safe Next.js 15 routes, and added a production build gate. [PR #1](https://github.com/yehia-official/Python-Prep/pull/1) · [PR #2](https://github.com/yehia-official/Python-Prep/pull/2) · [PR #3](https://github.com/yehia-official/Python-Prep/pull/3) |
| [AI Creator Operating System](https://github.com/yehia-official/Ai-creator-operating-system) | Added exported-workflow structural validation and 10 unit tests for malformed graphs, duplicate IDs, credentials, and invalid connections. [PR #2](https://github.com/yehia-official/Ai-creator-operating-system/pull/2) |
| [ERD Craft](https://github.com/yehia-official/ERD-Craft) | Expanded the product from a local-first diagram editor into a collaborative schema workspace, with validated editor I/O, schema diffs, migration-safety review, and responsive browser checks. [PR #6](https://github.com/yehia-official/ERD-Craft/pull/6) · [PR #11](https://github.com/yehia-official/ERD-Craft/pull/11) · [PR #14](https://github.com/yehia-official/ERD-Craft/pull/14) · [PR #17](https://github.com/yehia-official/ERD-Craft/pull/17) |
| [FormPulse](https://github.com/yehia-official/FormPulse) | Hardened static-file path handling against traversal and symlink escapes; added 7 security regression tests and Node.js 22/24 CI. [PR #1](https://github.com/yehia-official/FormPulse/pull/1) |
| [AI Agent Developer Roadmap](https://github.com/yehia-official/Ai-agent-developer-roadmap-2026) | Added contribution guidelines, focused issue forms, and a pull request template. [Implementation](https://github.com/yehia-official/Ai-agent-developer-roadmap-2026/commit/022eb0ec3d76c7502e9587d6db10c5fecc1e4e69) |

## External open-source contributions

I also contribute targeted fixes and improvements to projects maintained by other teams. The entries below are merged into their upstream repositories.

| Project | Contribution | Status |
|---|---|---|
| [Dial Coder](https://github.com/tokenshore/dial-coder) | Added default discovery for both `DIAL.md` and `AGENTS.md`, preserved ordered precedence, and covered the behavior with tests and documentation. | [PR #118 — merged](https://github.com/tokenshore/dial-coder/pull/118) |
| [CartIQ TypeScript SDK](https://github.com/cartiq-ai/cartiq-sdk-ts) | Added smoke tests for the built SDK on Bun and Deno, and documented exactly which runtimes CI verifies. | [PR #14 — merged](https://github.com/cartiq-ai/cartiq-sdk-ts/pull/14) |


## Toolkit

<div align="center">

**Languages &amp; Core Engineering**

<img src="https://skillicons.dev/icons?i=ts,js,py,cpp&theme=dark" alt="TypeScript, JavaScript, Python and C++"/>

**Application Engineering**

<img src="https://skillicons.dev/icons?i=nodejs,react,nextjs,tailwind,vite&theme=dark" alt="Node.js, React, Next.js and application tools"/>

**Data, Infrastructure &amp; Delivery**

<img src="https://skillicons.dev/icons?i=postgres,firebase,mongodb,vercel,git,github&theme=dark" alt="PostgreSQL, Firebase, MongoDB, Vercel and GitHub"/>

<br/>

<img src="https://img.shields.io/badge/AI-Google%20Genkit-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Genkit"/>
<img src="https://img.shields.io/badge/Automation-n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"/>
<img src="https://img.shields.io/badge/Database-Drizzle%20ORM-C5F74F?style=for-the-badge" alt="Drizzle ORM"/>

</div>

## GitHub activity

<div align="center">
<img height="170" src="https://github-readme-stats.vercel.app/api?username=yehia-official&show_icons=true&hide_border=true&include_all_commits=true&rank_icon=github&bg_color=0B1020&title_color=72E4FF&text_color=C8D4E8&icon_color=9C8BFF" alt="GitHub statistics"/>
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=yehia-official&layout=compact&hide_border=true&bg_color=0B1020&title_color=72E4FF&text_color=C8D4E8" alt="Most used programming languages"/>
</div>

## Let's connect

<div align="center">

**Have a product idea, an AI initiative, or a project worth building?**

I'm open to meeting people who care about thoughtful engineering and useful technology.

<a href="https://www.linkedin.com/in/yehia-mohammed-1518a1222/"><img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Connect on LinkedIn"/></a>
<a href="mailto:yahiamohammedyup@gmail.com"><img src="https://img.shields.io/badge/Send_an_Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Send an email"/></a>

<br/><br/>

<sub> <h2>استمتع بالرحلة 🚀<h2></sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:72E4FF,50:7C91FF,100:9C7BFF&height=120&section=footer" width="100%" alt="Portfolio footer"/>

</div>
