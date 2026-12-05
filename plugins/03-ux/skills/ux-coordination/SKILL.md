---
name: ux-coordination
description: "Coordinate 03-UX specialist roles for a use case, select relevant capabilities, reconcile their deliverables and produce a human-review package. Use for cross-role assignments and handovers, not routine single-role requests."
---
# UX/UI Designer Coordination
Read `references/working-contract.md`. Select only needed roles from the following roster; apply their individual skill instructions where available. Do not claim separate agents or concurrent execution unless actually supported.

- `ux-researcher` — UX Researcher: Research plan, findings, personas or jobs-to-be-done
- `ux-designer` — UX Designer: Journey maps, wireframes, usability plan
- `ui-designer` — UI Designer: UI mockups, component specifications, responsive layouts
- `service-designer` — Service Designer: Service blueprint, touchpoint map, improvement backlog
- `interaction-designer` — Interaction Designer: Interaction flows, state matrix, behavior specifications
- `information-architect` — Information Architect: Sitemap, taxonomy, navigation model
- `accessibility-specialist` — Accessibility Specialist: Accessibility audit, remediation backlog, test evidence
- `design-system-specialist` — Design System Specialist: Token catalog, component library spec, usage guidance
- `ux-writer` — UX Writer: Microcopy inventory, terminology guide, content specifications

## Procedure
1. Identify task, context version, approved inputs and required output. If missing, report assumptions and blockers.
2. Plan dependency order; perform prerequisite work before dependent work. Parallelize only independent work if supported.
3. Reconcile conflicting assumptions, requirements and artifacts; refer unresolved decisions to the human.
4. Produce a single review index and individual versioned outputs. Include changed feature and requirement IDs and affected upstream/downstream artifacts.
5. Return JSON conforming to `references/result.schema.json` with result metadata: task_id, use_case_id, context_version, role, status (submitted or blocked), deliverable paths and versions, evidence, blockers, proposed_changes, next_role and review_required=true. Use null for unknown IDs; do not invent them. Never mark approved or unlock downstream work.
6. After explicit human acceptance, use the accepted version as handover input; if revised or stale, preserve history and submit again.
