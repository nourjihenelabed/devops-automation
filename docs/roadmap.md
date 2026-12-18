# Roadmap

## Phase 1: Foundations (in progress)
- FastAPI backend with health checks
- Connectors for Jenkins, Prometheus and GitHub
- Shared investigation state and LangGraph pipeline

## Phase 2: Agents
- **Monitoring:** turn a raw build log and metrics into a short, grounded report of what failed
- **Diagnosis:** identify the root cause and the file or commit responsible
- **Remediation:** produce ordered, actionable fix steps
- Human approval step before any action is taken

## Phase 3: Wider integrations
- Grafana, Loki (logs), SonarQube (code quality), Kubernetes and Docker

## Phase 4: Evaluation and research
- Build a benchmark of real pipeline failures
- Measure diagnosis accuracy and fix success
- Explore smaller, locally run models so teams can keep their data in-house
