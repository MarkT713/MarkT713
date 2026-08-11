# Mark Testa — AI Integration & Automation

I am an IT professional supporting roughly 200 dental-office clients while building secure, human-controlled AI systems that automate real operational workflows.

I am targeting **AI Integration Engineer, AI Automation Engineer, Applied AI Engineer, and AI Solutions Engineer** roles in Chicago or remote environments.

## 42-second portfolio walkthrough

[![Animated preview of Mark Testa's secure, cost-aware AI integration portfolio](assets/portfolio-demo.gif)](assets/mark-testa-ai-portfolio-demo.mp4)

Select the preview to open the full MP4. Every screen uses synthetic data and links to inspectable repositories, tests, evaluations, releases, and passing CI.

## What I build

- AI agents and copilots that automate intake, triage, retrieval, approval, and service workflows
- Permission-aware RAG systems that exclude unauthorized content before retrieval scoring
- Human-in-the-loop controls for consequential actions
- Deterministic evaluations, security regression tests, audit evidence, and Dockerized demos
- Cost-aware architectures that use deterministic code, retrieval limits, caching, routing, and compact context before spending tokens

## Flagship projects

| Project | Business problem | Engineering evidence |
|---|---|---|
| [Enterprise RAG Assistant](https://github.com/MarkT713/enterprise-rag-assistant) | Employees need useful answers without crossing document permissions | Pre-retrieval ACL enforcement, grounded citations, Entra access-token validation, audit evidence, adversarial tests, Docker, CI |
| [AI Service Desk Copilot](https://github.com/MarkT713/ai-service-desk-copilot) | Support teams need faster, safer ticket investigation and response drafting | Cost-aware workflow replay, 83.34% fewer modeled content tokens, 95.80% lower illustrative modeled cost, absolute conformance/safety gates, human approval, Docker, CI |
| [Dental AI Receptionist](https://github.com/MarkT713/dental-ai-receptionist) | Dental offices need safe after-hours intake without uncontrolled booking | Structured intake, safety escalation, mock PMS, staff approval queue, deterministic evaluations |
| [LLM Evaluation Governance Harness](https://github.com/MarkT713/llm-eval-governance-harness) | Teams need reproducible quality and safety gates before releasing AI behavior | Provider-neutral evaluations, red-team cases, approval gates, auditable results, CI |
| [SOC Analyst Portfolio](https://github.com/MarkT713/SOC-Analyst-Portfolio) | Security teams need analysts who can investigate and communicate clearly | Incident-response investigations, SIEM triage, MITRE ATT&CK mapping, forensics evidence |

## Token-cost discipline

I do not treat a larger prompt or a more expensive model as the default solution. My engineering approach is:

1. Resolve deterministic work in code before calling a model.
2. Filter and rank evidence before generation so irrelevant context never consumes tokens.
3. Route simple and complex tasks to different execution paths.
4. Cache stable, identity- and policy-scoped intermediate results without treating cache keys as authorization.
5. Use structured outputs and compact prompts instead of conversational prompt growth.
6. Measure input tokens, output tokens, estimated cost, and conformance together—and provider latency when live calls exist.
7. Reject an optimization if it saves tokens by reducing correctness or security.

The service-desk project now publishes a reproducible **baseline-versus-optimized modeled replay**: 8,134 → 1,355 content tokens (**83.34% reduction**) and $0.125220 → $0.005257 illustrative modeled cost (**95.80% reduction**) with 100/100 deterministic fixture conformance and zero fixture-defined safety failures. It is explicitly not provider billing, independent live-model quality, or a production-savings claim.

## Core stack

`Python` · `FastAPI` · `Pydantic` · `Pytest` · `Ruff` · `Docker` · `GitHub Actions` · `Microsoft Entra ID` · `RAG` · `LLM evaluations` · `REST APIs` · `SQLite`

## What employers can inspect

Every flagship project is designed to provide inspectable evidence rather than unsupported claims:

- Runnable local demonstrations
- Synthetic data instead of employer or customer information
- Automated tests and offline evaluations
- Security boundaries and honest limitations
- Architecture and threat-model documentation
- Versioned releases and passing GitHub Actions

## Current objective

I am looking for a team that needs someone who can connect AI capabilities to existing business systems, automate workflows safely, and continuously reduce operating cost without sacrificing answer quality or control.
