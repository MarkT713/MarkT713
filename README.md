# Mark Testa — AI Integration & Automation

I am an IT professional supporting roughly 200 dental-office clients while building secure, human-controlled AI systems that automate real operational workflows.

I am targeting **AI Integration Engineer, AI Automation Engineer, Applied AI Engineer, and AI Solutions Engineer** roles in Chicago or remote environments.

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
| [AI Service Desk Copilot](https://github.com/MarkT713/ai-service-desk-copilot) | Support teams need faster, safer ticket investigation and response drafting | Synthetic ticket workflow, cited runbooks, security triage, human approval, evaluations, Docker |
| [Dental AI Receptionist](https://github.com/MarkT713/dental-ai-receptionist) | Dental offices need safe after-hours intake without uncontrolled booking | Structured intake, safety escalation, mock PMS, staff approval queue, deterministic evaluations |
| [LLM Evaluation Governance Harness](https://github.com/MarkT713/llm-eval-governance-harness) | Teams need reproducible quality and safety gates before releasing AI behavior | Provider-neutral evaluations, red-team cases, approval gates, auditable results, CI |
| [SOC Analyst Portfolio](https://github.com/MarkT713/SOC-Analyst-Portfolio) | Security teams need analysts who can investigate and communicate clearly | Incident-response investigations, SIEM triage, MITRE ATT&CK mapping, forensics evidence |

## Token-cost discipline

I do not treat a larger prompt or a more expensive model as the default solution. My engineering approach is:

1. Resolve deterministic work in code before calling a model.
2. Filter and rank evidence before generation so irrelevant context never consumes tokens.
3. Route simple and complex tasks to different execution paths.
4. Cache stable, permission-safe intermediate results.
5. Use structured outputs and compact prompts instead of conversational prompt growth.
6. Measure input tokens, output tokens, latency, estimated cost, and quality together.
7. Reject an optimization if it saves tokens by reducing correctness or security.

My next portfolio benchmark is focused specifically on publishing reproducible **baseline-versus-optimized token and cost measurements** with quality gates in CI.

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
