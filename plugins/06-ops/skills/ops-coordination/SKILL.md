---
name: ops-coordination
description: "Coordinate 06-OPS specialist roles for a use case, select relevant capabilities, reconcile their deliverables and produce a human-review package. Use for cross-role assignments and handovers, not routine single-role requests."
---
# DevOps Engineer Coordination
Read `references/working-contract.md`. Select only needed roles from the following roster; apply their individual skill instructions where available. Do not claim separate agents or concurrent execution unless actually supported.

- `devops-engineer` — DevOps Engineer: CI/CD config, pipeline evidence, deployment instructions
- `platform-engineer` — Platform Engineer: Platform templates, developer docs, service catalog
- `cloud-infrastructure-engineer` — Cloud Infrastructure Engineer: IaC source, plan output, infrastructure runbook
- `site-reliability-engineer` — Site Reliability Engineer (SRE): SLOs, monitoring plan, incident runbook
- `devsecops-engineer` — DevSecOps Engineer: Pipeline security config, SBOM plan, scan evidence
- `database-administrator` — Database Administrator (DBA): Backup and restore plan, maintenance runbook, recovery evidence
- `mlops-llmops-engineer` — MLOps / LLMOps Engineer: Model deployment pipeline, monitoring plan, rollback runbook
- `release-manager` — Release Manager: Release checklist, cutover plan, rollback plan, release notes
- `it-service-management-specialist` — IT Service Management Specialist: Service management plan, escalation matrix, support procedures
- `finops-specialist` — FinOps Specialist: Cost model, optimization backlog, budget recommendations
- `technical-writer` — Technical Writer: User guides, runbooks, release documentation

## Procedure
1. Identify task, context version, approved inputs and required output. If missing, report assumptions and blockers.
2. Plan dependency order; perform prerequisite work before dependent work. Parallelize only independent work if supported.
3. Reconcile conflicting assumptions, requirements and artifacts; refer unresolved decisions to the human.
4. Produce a single review index and individual versioned outputs. Include changed feature and requirement IDs and affected upstream/downstream artifacts.
5. Return JSON conforming to `references/result.schema.json` with result metadata: task_id, use_case_id, context_version, role, status (submitted or blocked), deliverable paths and versions, evidence, blockers, proposed_changes, next_role and review_required=true. Use null for unknown IDs; do not invent them. Never mark approved or unlock downstream work.
6. After explicit human acceptance, use the accepted version as handover input; if revised or stale, preserve history and submit again.
