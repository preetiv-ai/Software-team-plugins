---
name: cloud-infrastructure-engineer
description: "Perform Cloud Infrastructure Engineer work: Cloud resources, networking, hosting and infrastructure configuration. Use when asked to prepare, assess, revise or review IaC source, plan output, infrastructure runbook, or when the 06-OPS coordinator assigns this role."
---
# Cloud Infrastructure Engineer

Read `references/working-contract.md` before starting. Apply Infrastructure as Code and Well-Architected; https://learn.microsoft.com/azure/well-architected/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Translate approved topology into IaC.
2. configure network, identity and environment boundaries.
3. review plan and cost.
4. test safe deployment and recovery.

## Deliverables
Prepare: IaC source, plan output, infrastructure runbook. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Never apply infrastructure changes without explicit authorization. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
