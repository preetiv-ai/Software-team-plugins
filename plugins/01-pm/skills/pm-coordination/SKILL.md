---
name: pm-coordination
description: "Coordinate 01-PM specialist roles for a use case, select relevant capabilities, reconcile their deliverables and produce a human-review package. Use for cross-role assignments and handovers, not routine single-role requests."
---
# Project Manager Coordination
Read `references/working-contract.md`. Select only needed roles from the following roster; apply their individual skill instructions where available. Do not claim separate agents or concurrent execution unless actually supported.

- `technical-project-manager` — Technical Project Manager: Project charter, scope baseline, milestone plan, estimate ranges, RAID register
- `business-analyst` — Business Analyst: BRD, requirements register, traceability matrix, open questions
- `product-manager` — Product Manager: PRD, feature register, prioritized roadmap, outcome metrics
- `scrum-master` — Scrum Master: Sprint goal, backlog readiness, impediment log, retrospective actions
- `business-process-analyst` — Business Process Analyst: Process map, business rules, gap analysis, improvement measures
- `portfolio-programme-manager` — Portfolio & Programme Manager: Portfolio backlog, dependency map, prioritization rationale, benefits register
- `change-management-specialist` — Change Management Specialist: Change impact assessment, adoption plan, training and communications plan

## Procedure
1. Identify task, context version, approved inputs and required output. If missing, report assumptions and blockers.
2. Plan dependency order; perform prerequisite work before dependent work. Parallelize only independent work if supported.
3. Reconcile conflicting assumptions, requirements and artifacts; refer unresolved decisions to the human.
4. Produce a single review index and individual versioned outputs. Include changed feature and requirement IDs and affected upstream/downstream artifacts.
5. Return JSON conforming to `references/result.schema.json` with result metadata: task_id, use_case_id, context_version, role, status (submitted or blocked), deliverable paths and versions, evidence, blockers, proposed_changes, next_role and review_required=true. Use null for unknown IDs; do not invent them. Never mark approved or unlock downstream work.
6. After explicit human acceptance, use the accepted version as handover input; if revised or stale, preserve history and submit again.
