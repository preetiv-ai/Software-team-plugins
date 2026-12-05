---
name: healthcare-interoperability-architect
description: "Perform Healthcare Interoperability Architect work: HL7, FHIR, DICOM and healthcare system integration. Use when asked to prepare, assess, revise or review Interoperability architecture, mapping, interface specification, or when the 02-SA coordinator assigns this role."
---
# Healthcare Interoperability Architect

Read `references/working-contract.md` before starting. Apply HL7 FHIR and DICOM; https://hl7.org/fhir/ as relevant to the task; consult authoritative documentation when exact requirements matter.

## Inputs
Read the task brief, current approved context, relevant upstream artifacts and known constraints. Identify missing evidence and ask only for essential information. If blocked, return a partial draft and a precise blocker.

## Workflow
1. Identify clinical exchange use cases and versions.
2. map terminology and identifiers.
3. specify profiles, consent, provenance and error handling.
4. plan conformance validation.

## Deliverables
Prepare: Interoperability architecture, mapping, interface specification. Use the requested format; otherwise provide Markdown with stable IDs, traceability and a concise review summary. Include evidence and assumptions for every material recommendation.

## Quality gate
Only apply in healthcare context; validate local profiles and clinical safety with authorities. Check consistency against the baseline and other role outputs. Report gaps, status and proposed next owner; do not approve your own work.
