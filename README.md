<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/header.svg">
  <source media="(prefers-color-scheme: light)" srcset="./profile/header-light.svg">
  <img alt="Root cause, by Caio Vinícius. Senior Backend Engineer on the way to Software Architect" src="./profile/header.svg" width="100%">
</picture>

<p align="right"><a href="./README.pt-BR.md">🇧🇷 Leia em português</a></p>

> I take backend systems from fragile to dependable: performance, test reliability, cloud migration, and the agent tooling that speeds it all up.

8 years in tech, 5 of them building Java backends. Remote from Brasília, Brazil.

## Now

<!-- NOW:START -->
- 🔨 **Building:** Vortex, an inventory system with an MCP server, SNS/SQS events and alerts sent to Turnward
- 📚 **Next up:** Claude Certified Architect (Foundations), then OCP Java 21
<!-- NOW:END -->

<sub>Refreshed weekly by a Claude Code agent that opens a PR; I review and merge it.</sub>

## Writing

**[Root cause](https://caiocv18.substack.com/s/root-cause)**, a new story every week. Something breaks, surprises me or makes me curious; I go after the why and write down what I found.

<!-- WRITING:START -->
- [Who installed Sherex? Five ways to have no one in the loop](https://caiocv18.substack.com/p/who-installed-sherex) <sub>Dec 27, 2026</sub>
- [The first hiring exam for Brazil’s data protection agency covers AI agent security](https://caiocv18.substack.com/p/brazil-data-protection-exam-ai-agents) <sub>Dec 24, 2026</sub>
- [I deleted my Orca project by accident, and no file was lost](https://caiocv18.substack.com/p/i-deleted-my-orca-project) <sub>Dec 22, 2026</sub>
<!-- WRITING:END -->

## Selected work

| Problem | Approach | Result |
|---|---|---|
| An event-pipeline step took 10+ min and exhausted the DB connection pool | Serialized the consumer, swapped O(N) list lookups for sets, batched the inserts | **10+ min → ~6 s** |
| Large-range data export crashed with OOM | End-to-end streaming: O(1) reads, paged table, SXSSF Excel, low-level PDF (SXSSF alone was not enough) | **Constant memory**, OOM gone |
| Inherited E2E suite with dozens of failing regressions | Removed swallowed waits and catches pattern by pattern, one small PR each, plus strict SQL seeds and cleanups | **0 failed · 0 flaky** in the full regression |
| Legacy apps with little or no unit testing | Honest coverage (justified excludes only, dead code removed), then a coverage gate in the build | **100%** on all JaCoCo counters |
| Repetitive manual steps in a Java EE → cloud migration | Google ADK agents on shared building blocks, with guardrails in 3 layers (command allowlist, timeout, output truncation) | Manual setup turned into **reviewable agent runs** |

**Side projects:** [`agent-code-cli-java`](https://github.com/caiocv18/agent-code-cli-java) and [`agent-code-cli-rust`](https://github.com/caiocv18/agent-code-cli-rust), an agent runtime written from scratch (agent loop, tools, permission gating, context compaction) in Java 25 and Rust. The Rust build sits at 96.8% coverage and ships as a 5.5 MB binary.

## Open source

<!-- OSS:START -->
**16 pull requests** merged into other people's projects: Jackson (6), Orca (5), anki-mc (2), pandoc (2) and ai-memory (1). [See them all](https://github.com/search?type=pullrequests&q=is%3Apr+is%3Amerged+is%3Apublic+author%3Acaiocv18+-user%3Acaiocv18).
<!-- OSS:END -->

## How I work with agents

Agents do the legwork; gates and a human decide what ships.

```mermaid
flowchart LR
    S[Skill<br/>versioned playbook] --> H[Hooks<br/>guardrails · statusline]
    H --> A[Subagents<br/>isolated context]
    A --> G{Gates<br/>tests · coverage}
    G -- fail --> A
    G -- pass --> R[Human review]
    R --> C[Signed commit<br/>push on my go]
```

Claude Code · Codex CLI · Antigravity CLI · MCP · Ollama. Skills repo: *coming soon*.

## Stack

[![Stack](https://skillicons.dev/icons?i=java,spring,kotlin,kafka,gcp,aws,docker,kubernetes,terraform,postgres&theme=dark)](https://skillicons.dev)

Also: WebFlux · Quarkus · JPA/Hibernate · Pub/Sub · ActiveMQ · MongoDB · Redis · Oracle · SQL Server · Keycloak · Resilience4j · Datadog · GitLab CI · JUnit · Testcontainers · JaCoCo · Playwright.

## Learning

- ☕ OCP Java SE 21 ([study log](https://github.com/caiocv18/road-to-java-ocp-17))
- 🏛️ Software architecture, DDD and event-driven design
- ✅ AWS Certified Cloud Practitioner · 🎓 BSc Computer Science (UCB) · Postgrad Full-Stack (PUCRS)

---

<p align="center">
  <a href="mailto:caioviniciuscv18@gmail.com">Email</a> ·
  <a href="https://caiocv18.substack.com">Substack</a> ·
  <a href="https://medium.com/@caiocv18">Medium</a>
  <br/>
  <sub>⛪ Catholic · ⚜️ Scout · 🐱×4 🐶×3 · 🎸 John Mayer · 🚛 Euro Truck Simulator 2 · 🍵 tea-powered</sub>
</p>
