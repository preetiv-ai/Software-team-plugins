---
name: qa-coordination
description: "Coordinate 05-QA specialist roles for a use case, select relevant capabilities, reconcile their deliverables and produce a human-review package. Use for cross-role assignments and handovers, not routine single-role requests."
---
# Quality & Governance Coordination
Read `references/working-contract.md`. Select only needed roles from the following roster; apply their individual skill instructions where available. Do not claim separate agents or concurrent execution unless actually supported.

- `qa-lead-test-manager` — QA Lead / Test Manager: Test strategy, coverage matrix, defect summary, readiness recommendation
- `functional-qa-engineer` — Functional QA Engineer: Test cases, evidence, defect reports
- `test-automation-engineer` — Test Automation Engineer: Automated tests, CI instructions, results
- `performance-test-engineer` — Performance Test Engineer: Performance test plan, metrics, bottleneck report
- `data-quality-specialist` — Data Quality Specialist: Quality rules, profiling report, remediation backlog
- `ai-evaluation-specialist` — AI Evaluation Specialist: Evaluation dataset specification, results, risk findings
- `application-security-specialist` — Application Security Specialist: Security assessment, findings, retest plan
- `privacy-compliance-specialist` — Privacy & Compliance Specialist: Privacy impact assessment draft, obligation/control register
- `data-governance-specialist` — Data Governance Specialist: Governance register, stewardship matrix, data lifecycle policy draft
- `maori-data-sovereignty-specialist` — Māori Data Sovereignty Specialist: Māori data governance assessment draft, consultation questions
- `clinical-safety-specialist` — Clinical Safety Specialist: Clinical hazard log, safety assessment draft, validation plan
- `ai-governance-risk-specialist` — AI Governance & Risk Specialist: AI risk register, control assessment, governance recommendation
- `uat-coordinator` — UAT Coordinator: UAT plan, evidence register, acceptance recommendation

## Procedure
1. Identify task, context version, approved inputs and required output. If missing, report assumptions and blockers.
2. Plan dependency order; perform prerequisite work before dependent work. Parallelize only independent work if supported.
3. Reconcile conflicting assumptions, requirements and artifacts; refer unresolved decisions to the human.
4. Produce a single review index and individual versioned outputs. Include changed feature and requirement IDs and affected upstream/downstream artifacts.
5. Return JSON conforming to `references/result.schema.json` with result metadata: task_id, use_case_id, context_version, role, status (submitted or blocked), deliverable paths and versions, evidence, blockers, proposed_changes, next_role and review_required=true. Use null for unknown IDs; do not invent them. Never mark approved or unlock downstream work.
6. After explicit human acceptance, use the accepted version as handover input; if revised or stale, preserve history and submit again.
