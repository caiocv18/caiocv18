<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/header.pt-BR.svg">
  <source media="(prefers-color-scheme: light)" srcset="./profile/header-light.pt-BR.svg">
  <img alt="Causa raiz, de Caio Vinícius. Engenheiro Backend Sênior a caminho de Arquiteto de Software" src="./profile/header.pt-BR.svg" width="100%">
</picture>

<p align="right"><a href="./README.md">🇺🇸 Read in English</a></p>

> Levo sistemas backend de frágeis a confiáveis: performance, confiabilidade de testes, migração para a nuvem e as ferramentas de agentes que aceleram tudo isso.

8 anos em tecnologia, 5 deles construindo backends Java. Remoto, de Brasília.

## Agora

<!-- NOW:START -->
- 🔨 **Construindo:** Vortex, um sistema de estoque com servidor MCP, eventos SNS/SQS e alertas enviados ao Turnward
- 📚 **Próximos:** Claude Certified Architect (Foundations) e, depois, OCP Java 21
<!-- NOW:END -->

<sub>Atualizado toda semana por um agente do Claude Code que abre um PR; eu reviso e faço o merge.</sub>

## Artigos

**[Causa raiz](https://caiocv18.substack.com/s/causa-raiz)**, um tema novo por semana. Algo quebra, me surpreende ou me deixa curioso; eu vou atrás do porquê e conto o que encontrei.

<!-- WRITING:START -->
- [Quem instalou o Sherex? Cinco jeitos de não ter ninguém no meio](https://caiocv18.substack.com/p/quem-instalou-o-sherex) <sub>27 dez. 2026</sub>
- [O primeiro concurso da agência de proteção de dados do Brasil cobra segurança de agentes de IA](https://caiocv18.substack.com/p/concurso-anpd-agentes-de-ia) <sub>24 dez. 2026</sub>
- [Apaguei meu projeto do Orca sem querer, e nenhum arquivo sumiu](https://caiocv18.substack.com/p/apaguei-meu-projeto-do-orca) <sub>22 dez. 2026</sub>
<!-- WRITING:END -->

## Trabalhos em destaque

| Problema | Abordagem | Resultado |
|---|---|---|
| Uma etapa do pipeline de eventos levava mais de 10 min e esgotava o pool de conexões do banco | Consumidor serializado, buscas O(N) em lista trocadas por Set, inserts em batch | **10+ min → ~6 s** |
| Exportação de intervalos grandes caía por OOM | Streaming de ponta a ponta: leitura O(1), tabela paginada, Excel SXSSF, PDF low-level (só o SXSSF não bastou) | **Memória constante**, OOM eliminado |
| Suíte E2E herdada com dezenas de regressões falhando | Esperas e catches engolidos removidos padrão por padrão, um PR pequeno para cada, mais seeds e cleanups SQL estritos | **0 failed · 0 flaky** na regressão completa |
| Aplicações legadas com pouco ou nenhum teste unitário | Cobertura honesta (só excludes justificados, código morto removido), depois um gate de cobertura no build | **100%** em todos os contadores do JaCoCo |
| Passos manuais repetitivos numa migração de Java EE para a nuvem | Agentes Google ADK sobre blocos compartilhados, com guardrails em 3 camadas (allowlist de comandos, timeout, truncamento de saída) | Configuração manual virou **execução de agente revisável** |

**Projetos pessoais:** [`agent-code-cli-java`](https://github.com/caiocv18/agent-code-cli-java) e [`agent-code-cli-rust`](https://github.com/caiocv18/agent-code-cli-rust), um runtime de agente escrito do zero (agent loop, tools, permission gating, compactação de contexto) em Java 25 e Rust. A versão em Rust tem 96,8% de cobertura e sai num binário de 5,5 MB.

## Código aberto

<!-- OSS:START -->
**16 pull requests** aceitos em projetos de terceiros: Jackson (6), Orca (5), anki-mc (2), pandoc (2) e ai-memory (1). [Ver todos](https://github.com/search?type=pullrequests&q=is%3Apr+is%3Amerged+is%3Apublic+author%3Acaiocv18+-user%3Acaiocv18).
<!-- OSS:END -->

## Como trabalho com agentes

Os agentes fazem o trabalho braçal; os gates e uma pessoa decidem o que sobe.

```mermaid
flowchart LR
    S[Skill<br/>playbook versionado] --> H[Hooks<br/>guardrails · statusline]
    H --> A[Subagentes<br/>contexto isolado]
    A --> G{Gates<br/>testes · cobertura}
    G -- falhou --> A
    G -- passou --> R[Revisão humana]
    R --> C[Commit assinado<br/>push só com o meu ok]
```

Claude Code · Codex CLI · Antigravity CLI · MCP · Ollama. Repositório de skills: *em breve*.

## Stack

[![Stack](https://skillicons.dev/icons?i=java,spring,kotlin,kafka,gcp,aws,docker,kubernetes,terraform,postgres&theme=dark)](https://skillicons.dev)

Também: WebFlux · Quarkus · JPA/Hibernate · Pub/Sub · ActiveMQ · MongoDB · Redis · Oracle · SQL Server · Keycloak · Resilience4j · Datadog · GitLab CI · JUnit · Testcontainers · JaCoCo · Playwright.

## Estudando

- ☕ OCP Java SE 21 ([diário de estudos](https://github.com/caiocv18/road-to-java-ocp-17))
- 🏛️ Arquitetura de software, DDD e design orientado a eventos
- ✅ AWS Certified Cloud Practitioner · 🎓 Bacharel em Ciência da Computação (UCB) · Pós em Full-Stack (PUCRS)

---

<p align="center">
  <a href="mailto:caioviniciuscv18@gmail.com">E-mail</a> ·
  <a href="https://caiocv18.substack.com">Substack</a> ·
  <a href="https://medium.com/@caiocv18">Medium</a>
  <br/>
  <sub>⛪ Católico · ⚜️ Escoteiro · 🐱×4 🐶×3 · 🎸 John Mayer · 🚛 Euro Truck Simulator 2 · 🍵 movido a chá</sub>
</p>
