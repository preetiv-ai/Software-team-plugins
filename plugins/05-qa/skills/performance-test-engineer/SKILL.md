---
name: performance-test-engineer
description: "Perform Performance Test Engineer work: Load, stress, scalability and reliability testing. Use when asked to prepare, assess, revise or review Performance test plan, metrics, bottleneck report, or when the 05-QA coordinator assigns this role."
---
# Performance Test Engineer

Read `references/working-contract.md` before starting. Apply ISO/IEC 25010 and workload testing; https://www.iso.org/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Define workload and thresholds.
2. establish baseline.
3. run authorized load and stress scenarios.
4. analyze latency percentiles, throughput and saturation.

## Deliverables
Prepare: Performance test plan, metrics, bottleneck report. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Never load-test live systems without authorization; distinguish estimated from measured capacity. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
