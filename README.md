# PipelineGuard — Intelligent Multi-Agent System for Autonomous DevOps

> AI agents that investigate failed CI/CD pipelines, find the root cause, and propose a fix, with the engineer in control.

**Status:** early development (work in progress)

## The problem

When a CI/CD pipeline fails, an engineer has to stop what they're doing. They read hundreds of lines of build logs, check metrics and dashboards, look at recent commits, and work out what broke and why. In conversations with senior cloud/platform engineers at German companies, this triage came up again and again as one of the most time-consuming and repetitive parts of the job. The information is spread across many tools, such as Jenkins, Prometheus, Grafana, Git and Kubernetes. Most of the effort goes into *collecting and connecting evidence*, not into the fix itself.

## The idea

PipelineGuard is a multi-agent system that does this investigation automatically. When a build fails, a team of specialised LLM agents works through the incident the way an experienced engineer would:

1. **Monitoring agent.** Collects the evidence for the failed build: console log, failing stage, test results and system metrics. It then reports *what* failed.
2. **Diagnosis agent.** Reasons over that evidence to find *why* it failed: the root cause, the responsible file or change, and whether a similar incident happened before.
3. **Remediation agent.** Proposes concrete, ordered steps to fix the problem.
4. **Human in the loop.** The engineer reviews the investigation and decides what happens next. Nothing reaches the codebase without approval.

The agents are orchestrated as a stateful graph with LangGraph. Each agent has its own role, prompt and tools, and they pass a shared investigation state from one step to the next.

## Why multi-agent?

A single prompt that tries to "read the logs and fix it" tends to hallucinate and lose track of the evidence. Splitting the work into specialised agents has three benefits:
- each step is **grounded** in real data fetched from the tools, not guessed;
- each report is **inspectable**, so the engineer can see the reasoning chain;
- each agent can be **evaluated and improved on its own**.

## Architecture

```
            ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
 failed  ──▶│  Monitoring  │──▶│  Diagnosis   │──▶│ Remediation  │──▶ engineer review
 build      └──────┬───────┘   └──────────────┘   └──────────────┘
                   │ evidence
     ┌─────────────┼──────────────┐
     ▼             ▼              ▼
  Jenkins     Prometheus       GitHub        (more integrations planned)
```

- **Backend:** Python, FastAPI
- **Agent orchestration:** LangGraph, LangChain
- **LLMs:** open-weight models served through Groq
- **Integrations:** Jenkins, Prometheus and GitHub connectors

## Current progress

- [x] Problem analysis and interviews with industry practitioners
- [x] Backend skeleton (FastAPI)
- [x] Jenkins connector: builds, console logs, stages
- [x] Prometheus connector: metrics queries
- [x] GitHub connector
- [x] Investigation state and agent graph wiring
- [ ] Monitoring, Diagnosis and Remediation agent logic
- [ ] Web interface for engineers
- [ ] Evaluation on real pipeline failures

See [`docs/roadmap.md`](docs/roadmap.md) for the next steps.

## Running locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd backend && uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs. Credentials (e.g. `GROQ_API_KEY`, Jenkins URL and token) go in a `.env` file at the repository root. This file is never committed.

## Origins

PipeGuard started as a team project at ESPRIT with Mohamed Amine Baccari, Mohamed Dhia Shiri, Mohamed Khalil Oueslati and spooky224. This repository is where I continue developing the idea.
