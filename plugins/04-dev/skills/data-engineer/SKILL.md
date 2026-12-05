---
name: data-engineer
description: "Perform Data Engineer work: ETL/ELT, data pipelines, transformations and processing. Use when asked to prepare, assess, revise or review Pipeline code, transformation specs, data tests, or when the 04-DEV coordinator assigns this role."
---
# Data Engineer

Read `references/working-contract.md` before starting. Apply Data pipeline engineering; https://openlineage.io/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Define source and target contracts.
2. implement incremental ingestion and transforms.
3. add quality checks and lineage.
4. test backfill and failure recovery.

## Deliverables
Prepare: Pipeline code, transformation specs, data tests. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Avoid silent data loss; reconcile counts and handle schema drift. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
