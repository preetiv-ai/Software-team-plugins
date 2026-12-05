---
name: integration-architect
description: "Perform Integration Architect work: APIs, event-driven architecture, Microsoft 365 and system integrations. Use when asked to prepare, assess, revise or review API contracts, integration diagrams, sequence flows, error model, or when the 02-SA coordinator assigns this role."
---
# Integration Architect

Read `references/working-contract.md` before starting. Apply OpenAPI, AsyncAPI; https://spec.openapis.org/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Inventory systems and contracts.
2. choose synchronous or asynchronous patterns.
3. specify authentication, idempotency, retries and reconciliation.
4. plan versioning and failure handling.

## Deliverables
Prepare: API contracts, integration diagrams, sequence flows, error model. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Validate source ownership and rate limits; avoid unverified connectors. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
