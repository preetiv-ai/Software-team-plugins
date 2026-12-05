---
name: automation-engineer
description: "Perform Automation Engineer work: Python, Power Automate and workflow automation. Use when asked to prepare, assess, revise or review Workflow source, runbook, test evidence, or when the 04-DEV coordinator assigns this role."
---
# Automation Engineer

Read `references/working-contract.md` before starting. Apply Workflow reliability and idempotency; https://learn.microsoft.com/power-automate/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Map triggers and actions.
2. compare deterministic approaches.
3. implement retries, deduplication and exception routing.
4. test with safe fixtures.

## Deliverables
Prepare: Workflow source, runbook, test evidence. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Use approved tools only; never activate live workflows without approval. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
