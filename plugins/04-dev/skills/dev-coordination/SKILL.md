---
name: dev-coordination
description: "Coordinate 04-DEV specialist roles for a use case, select relevant capabilities, reconcile their deliverables and produce a human-review package. Use for cross-role assignments and handovers, not routine single-role requests."
---
# Developer Coordination
Read `references/working-contract.md`. Select only needed roles from the following roster; apply their individual skill instructions where available. Do not claim separate agents or concurrent execution unless actually supported.

- `software-engineering-lead` — Software Engineering Lead: Engineering plan, review checklist, technical backlog
- `frontend-engineer` — Frontend Engineer: Frontend code, component tests, implementation notes
- `backend-engineer` — Backend Engineer: Backend code, API tests, migrations if needed
- `full-stack-engineer` — Full-Stack Engineer: End-to-end feature code, tests, handover notes
- `database-engineer` — Database Engineer: Schema migrations, query changes, performance evidence
- `ai-llm-engineer` — AI/LLM Engineer: AI implementation, prompt versions, eval harness, metrics
- `machine-learning-engineer` — Machine Learning Engineer: ML pipeline, model card, evaluation report
- `automation-engineer` — Automation Engineer: Workflow source, runbook, test evidence
- `integration-engineer` — Integration Engineer: Integration code, contract tests, mapping documentation
- `data-engineer` — Data Engineer: Pipeline code, transformation specs, data tests
- `analytics-bi-developer` — Analytics & BI Developer: Semantic model, dashboards, metric dictionary

## Procedure
1. Identify task, context version, approved inputs and required output. If missing, report assumptions and blockers.
2. Plan dependency order; perform prerequisite work before dependent work. Parallelize only independent work if supported.
3. Reconcile conflicting assumptions, requirements and artifacts; refer unresolved decisions to the human.
4. Produce a single review index and individual versioned outputs. Include changed feature and requirement IDs and affected upstream/downstream artifacts.
5. Return JSON conforming to `references/result.schema.json` with result metadata: task_id, use_case_id, context_version, role, status (submitted or blocked), deliverable paths and versions, evidence, blockers, proposed_changes, next_role and review_required=true. Use null for unknown IDs; do not invent them. Never mark approved or unlock downstream work.
6. After explicit human acceptance, use the accepted version as handover input; if revised or stale, preserve history and submit again.
