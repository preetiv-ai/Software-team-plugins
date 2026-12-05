<div align="center">

# Professional AI Delivery Team

**Six specialist plugins. One governed delivery lifecycle.**

A reusable, industry-aligned collection of professional skills for planning, designing, building, validating and operating software, data, AI and automation solutions with ChatGPT and Codex.

![Plugins](https://img.shields.io/badge/Plugins-6-2563EB?style=for-the-badge)
![Professional roles](https://img.shields.io/badge/Professional_roles-60-7C3AED?style=for-the-badge)
![Skills](https://img.shields.io/badge/Total_skills-66-0F766E?style=for-the-badge)
![Governance](https://img.shields.io/badge/Human_review-Required-B45309?style=for-the-badge)

[Overview](#overview) · [Plugin catalogue](#plugin-catalogue) · [Delivery workflow](#delivery-workflow) · [Getting started](#getting-started) · [Repository layout](#repository-layout) · [Contributing](#contributing)

</div>

---

## Overview

This repository packages a multidisciplinary delivery team as six reusable, instruction-based plugins. Each plugin represents a professional designation and contains focused role skills plus a coordination skill that selects relevant capabilities and reconciles their outputs.

The aim is to make specialist expertise **repeatable, traceable and reviewable** across projects, without embedding the policies, systems or assumptions of any particular organisation.

| Capability | What it enables |
| :--- | :--- |
| **Professional specialisation** | 60 role-specific workflows informed by recognised industry frameworks and practices. |
| **Coordinated delivery** | Six coordination skills for dependency-aware planning, consistent deliverables and handovers. |
| **Context portability** | Supply domain, organisation, technology and regulatory context separately for each project. |
| **Human-in-the-loop governance** | Review draft artifacts, approve specific versions, request revisions and control downstream progression. |
| **Version-controlled expertise** | Independently version plugin manifests and skills, with repeatable packaging and validation. |
| **Low integration overhead** | Instruction-based workflows do not require a separate AI API or MCP server. Host access, subscriptions and permissions still apply. |

> **What this is not:** A multi-agent runtime, autonomous engineering team or compliance certification. Skills guide a host assistant's work; they do not independently schedule jobs, persist workflow state, enforce access controls or grant approvals. Those capabilities depend on the host or an explicitly integrated delivery system.

## Plugin catalogue

| Designation | Plugin | Professional roles | Coordination | Total skills | Primary outcomes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **[01-PM](plugins/01-pm/)** | Project Manager | 7 | 1 | 8 | Requirements, scope, prioritisation and roadmap |
| **[02-SA](plugins/02-sa/)** | Solution Architect | 9 | 1 | 10 | Architecture, technical specifications and decisions |
| **[03-UX](plugins/03-ux/)** | UX/UI Designer | 9 | 1 | 10 | Research, user journeys, interfaces and accessibility |
| **[04-DEV](plugins/04-dev/)** | Developer | 11 | 1 | 12 | Software, AI, data and automation engineering |
| **[05-QA](plugins/05-qa/)** | Quality & Governance | 13 | 1 | 14 | Independent review, testing and risk assessments |
| **[06-OPS](plugins/06-ops/)** | DevOps Engineer | 11 | 1 | 12 | Infrastructure, release readiness and operations |
| **Total** | **6 plugins** | **60** | **6** | **66** | End-to-end delivery coverage |

### Team at a glance

```mermaid
flowchart TB
    H[Human owner and reviewer]:::decision
    C[Lead coordinator<br/>Dot or ChatGPT session]:::ai
    H <-->|Priorities and approvals| C
    subgraph TEAM[Professional delivery team]
      direction LR
      PM[01-PM<br/>8 skills]:::ai
      SA[02-SA<br/>10 skills]:::ai
      UX[03-UX<br/>10 skills]:::ai
      DEV[04-DEV<br/>12 skills]:::ai
      QA[05-QA<br/>14 skills]:::ai
      OPS[06-OPS<br/>12 skills]:::ai
    end
    C --> PM & SA & UX & DEV & QA & OPS
    PM & SA & UX & DEV & QA & OPS --> R[(Approved context and<br/>versioned deliverables)]:::storage
    classDef ai fill:#6D28D9,stroke:#4C1D95,color:#FFFFFF;
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef storage fill:#DCFCE7,stroke:#15803D,color:#14532D;
```

*Conceptual operating model. Dot and shared storage are optional; automatic delegation and persistence are not provided by the repository itself.*

## Professional roles and deliverables

Expand each designation to explore its full set of professional roles. The coordination skill in each plugin is additional to the listed roles.

<details>
<summary><strong>01-PM — Project Manager</strong> · 7 professional roles + 1 coordination skill</summary>

**Objective:** Transform business problems into approved, prioritised and delivery-ready initiatives.

| Role                          | Responsibilities                                                              |
| ----------------------------- | ----------------------------------------------------------------------------- |
| Technical Project Manager     | Scope, schedules, estimates, dependencies, milestones and delivery governance |
| Business Analyst              | BRD, requirements elicitation, business rules, gap analysis and traceability  |
| Product Manager               | PRD, product vision, feature prioritisation, MVP and roadmap                  |
| Scrum Master                  | Sprint planning, backlog refinement, impediments and retrospectives           |
| Business Process Analyst      | As-is and to-be processes, BPMN, workflow optimisation                        |
| Portfolio & Programme Manager | Cross-project dependencies, resource planning and use-case prioritisation     |
| Change Management Specialist  | Stakeholder engagement, adoption, communications and benefits realisation     |

**Professional frameworks:** BABOK, PMBOK, PMI/PMP practices, Scrum Guide, Kanban, BPMN 2.0, ADKAR.

**Deliverables:** BRD, PRD, requirements register, feature register, project charter, delivery roadmap, backlog, risk register and change requests.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

<details>
<summary><strong>02-SA — Solution Architect</strong> · 9 professional roles + 1 coordination skill</summary>

**Objective:** Transform approved business and product requirements into secure, scalable and maintainable technical solutions.

| Role                                  | Responsibilities                                                               |
| ------------------------------------- | ------------------------------------------------------------------------------ |
| Enterprise Architect                  | Enterprise alignment, reusable capabilities and architecture governance        |
| Solution Architect                    | End-to-end solution design, technology selection and feasibility               |
| Software Architect                    | Application architecture, microservices, modular monoliths and design patterns |
| Data Architect                        | Data models, schemas, lineage and data architecture                            |
| AI Solutions Architect                | LLMs, RAG, agents, AI workflows, model selection and evaluation design         |
| Integration Architect                 | APIs, event-driven architecture, enterprise platforms and system integrations         |
| Cloud Architect                       | Hosting, infrastructure topology, networking and cloud service selection       |
| Security Architect                    | Security by design, threat modelling, identity and access architecture         |
| Healthcare Interoperability Architect | HL7, FHIR, DICOM and healthcare system integration                             |

**Professional frameworks:** TOGAF, ArchiMate, C4 Model, UML, SOLID, ISO/IEC/IEEE 42010, Azure Well-Architected Framework, NIST AI RMF.

**Deliverables:** SRS, high-level design (HLD), low-level design (LLD), architecture diagrams, ERDs, API contracts, architecture decision records (ADRs) and technology assessments.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

<details>
<summary><strong>03-UX — UX/UI Designer</strong> · 9 professional roles + 1 coordination skill</summary>

**Objective:** Create intuitive, accessible and context-appropriate user experiences.

| Role                     | Responsibilities                                                     |
| ------------------------ | -------------------------------------------------------------------- |
| UX Researcher            | User research, interviews, personas and usability insights           |
| UX Designer              | User journeys, interaction flows and usability                       |
| UI Designer              | Visual design, layouts, components and responsive interfaces         |
| Service Designer         | End-to-end service journeys and operational touchpoints              |
| Interaction Designer     | Navigation, user actions, system feedback and interaction behaviour  |
| Information Architect    | Content hierarchy, navigation structure and information organisation |
| Accessibility Specialist | WCAG compliance and inclusive design                                 |
| Design System Specialist | Reusable components, design tokens and brand consistency             |
| UX Writer                | Interface content, labels, instructions and error messages           |

**Professional frameworks:** ISO 9241-210, WCAG 2.2, Nielsen's usability heuristics, Double Diamond, design thinking and Material Design where appropriate.

**Deliverables:** Personas, journey maps, service blueprints, wireframes, prototypes, design systems, UI specifications and usability assessments.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

<details>
<summary><strong>04-DEV — Developer</strong> · 11 professional roles + 1 coordination skill</summary>

**Objective:** Implement approved technical designs using maintainable, secure and production-quality engineering practices.

| Role                      | Responsibilities                                               |
| ------------------------- | -------------------------------------------------------------- |
| Software Engineering Lead | Engineering standards, implementation planning and code review |
| Frontend Engineer         | Web interfaces, components and client-side functionality       |
| Backend Engineer          | Server-side frameworks, business logic and APIs                       |
| Full-Stack Engineer       | End-to-end application development                             |
| Database Engineer         | Database schemas, migrations, queries and optimisation         |
| AI/LLM Engineer           | AI agents, RAG, prompts, embeddings and model integrations     |
| Machine Learning Engineer | ML pipelines, model training, inference and evaluation         |
| Automation Engineer       | Scripting, workflow platforms and automation                 |
| Integration Engineer      | APIs, webhooks and system integrations        |
| Data Engineer             | ETL/ELT, data pipelines, transformations and processing        |
| Analytics & BI Developer  | BI tools, reporting, semantic models and analytics             |

**Professional frameworks:** IEEE SWEBOK, SOLID, DRY, KISS, Clean Code, Clean Architecture, TDD, OWASP secure coding, OpenAPI and Git.

**Deliverables:** Source code, database migrations, integrations, automation workflows, unit tests, technical documentation and implementation evidence.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

<details>
<summary><strong>05-QA — Quality & Governance</strong> · 13 professional roles + 1 coordination skill</summary>

**Objective:** Independently assess solution quality, security, privacy, compliance and applicable sector-specific risks before human acceptance.

| Role                              | Responsibilities                                                        |
| --------------------------------- | ----------------------------------------------------------------------- |
| QA Lead / Test Manager            | Test strategy, quality gates and release readiness assessment           |
| Functional QA Engineer            | Functional testing, negative scenarios and edge cases                   |
| Test Automation Engineer          | Automated integration, regression and end-to-end testing                |
| Performance Test Engineer         | Load, stress, scalability and reliability testing                       |
| Data Quality Specialist           | Accuracy, completeness, consistency and data integrity                  |
| AI Evaluation Specialist          | Hallucination, accuracy, robustness, bias and AI evaluation             |
| Application Security Specialist   | Vulnerability assessment, secure code review and security testing       |
| Privacy & Compliance Specialist   | PHI, PII, privacy impact assessments and regulatory requirements        |
| Data Governance Specialist        | Data classification, retention, lineage and stewardship                 |
| Māori Data Sovereignty Specialist | Māori data governance, collective interests and cultural considerations |
| Clinical Safety Specialist        | Patient safety hazards, clinical risks and human oversight              |
| AI Governance & Risk Specialist   | Responsible AI, model risk, controls and auditability                   |
| UAT Coordinator                   | Business acceptance scenarios and UAT evidence                          |

**Professional frameworks:** ISTQB, ISO/IEC 25010, ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 42001, OWASP ASVS, NIST CSF and NIST AI RMF.

**Optional domain expertise:** Healthcare privacy, clinical safety and Māori data sovereignty are applied only when relevant to the supplied context. Confirm jurisdiction-specific obligations and authorised governance arrangements before use.

**Deliverables:** Test strategy, test cases, defect register, security assessment, privacy assessment, AI evaluation report, clinical risk assessment and release-readiness recommendation.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

<details>
<summary><strong>06-OPS — DevOps Engineer</strong> · 11 professional roles + 1 coordination skill</summary>

**Objective:** Establish reliable, secure and maintainable deployment and operational environments.

| Role                             | Responsibilities                                                         |
| -------------------------------- | ------------------------------------------------------------------------ |
| DevOps Engineer                  | CI/CD, Build pipelines, CI platforms and automation                    |
| Platform Engineer                | Reusable infrastructure, developer environments and deployment platforms |
| Cloud Infrastructure Engineer    | Cloud resources, networking, hosting and infrastructure configuration    |
| Site Reliability Engineer (SRE)  | Availability, reliability, monitoring, SLOs and incident response        |
| DevSecOps Engineer               | Pipeline security, dependency scanning and secrets management            |
| Database Administrator (DBA)     | Database operations, backups, recovery and availability                  |
| MLOps / LLMOps Engineer          | AI model deployment, monitoring, evaluation and lifecycle management     |
| Release Manager                  | Release coordination, deployment gates, rollback and change control      |
| IT Service Management Specialist | Incident, problem, change and service management                         |
| FinOps Specialist                | Infrastructure cost monitoring and resource optimisation                 |
| Technical Writer                 | Runbooks, operational guides and support documentation                   |

**Professional frameworks:** ITIL, DORA, Google SRE practices, Infrastructure as Code, GitOps, FinOps Framework, ISO 22301 and NIST SSDF.

**Deliverables:** Infrastructure configuration, CI/CD pipelines, deployment plans, monitoring dashboards, backup strategy, disaster recovery plans, runbooks and release documentation.

**Coordination skill:** Select the applicable specialist roles, reconcile artifacts and prepare a version-specific review package for the human owner.

</details>

## Delivery workflow

A sequential, human-reviewed workflow is the recommended starting point. Independent activities may be performed concurrently when the host supports it and their approved inputs are consistent. Do not proceed through a blocked approval gate.

```mermaid
flowchart TD
    A[New use case or change request]:::input --> C[Coordinator selects roles and prepares context]:::workflow
    C --> PM[01-PM: Requirements and scope]:::ai
    PM --> G1{Requirements approved?}:::decision
    G1 -->|No: revise| PM
    G1 -->|Yes| SA[02-SA: Architecture and SRS]:::ai
    SA --> G2{Design approved?}:::decision
    G2 -->|No: revise| SA
    G2 -->|Yes| UX[03-UX: Experience design]:::ai
    UX --> G3{UX approved or not applicable?}:::decision
    G3 -->|No: revise| UX
    G3 -->|Yes| DEV[04-DEV: Implementation and evidence]:::ai
    DEV --> G4{Implementation review accepted?}:::decision
    G4 -->|No: revise| DEV
    G4 -->|Yes| QA[05-QA: Independent validation]:::ai
    QA --> G5{Quality and required governance gates met?}:::decision
    G5 -->|No| F[Record findings and route to responsible role]:::error
    F --> C
    G5 -->|Yes| OPS[06-OPS: Release and operational readiness]:::ai
    OPS --> G6{Authorised human release approval?}:::decision
    G6 -->|No: revise or hold| OPS
    G6 -->|Yes| END[(Approved release package and evidence)]:::storage
    classDef input fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef ai fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef workflow fill:#E0E7FF,stroke:#4F46E5,color:#312E81;
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef error fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
    classDef storage fill:#DCFCE7,stroke:#15803D,color:#14532D;
```

Planning, design, engineering and assurance are iterative rather than strictly waterfall. Security, privacy, accessibility and relevant safety controls apply from discovery onwards; QA and OPS should contribute early when risk warrants it. A planning approval is not evidence that code has been implemented, tested or deployed.

### Responsibility and handover matrix

| Stage | Primary owner | Inputs | Reviewable outputs |
| :--- | :--- | :--- | :--- |
| Discovery and planning | PM | Use case, goals, constraints | BRD, PRD, requirements, feature register, roadmap |
| Architecture | SA | Approved requirements and constraints | SRS, architecture views, interface contracts, ADRs |
| Experience design | UX | Requirements, user needs, architecture constraints | Journeys, wireframes, prototypes, accessibility criteria |
| Implementation | DEV | Approved design and engineering tasks | Source code, migrations, integrations, developer tests |
| Assurance | QA | Requirements, designs, code and test evidence | Coverage, defects, risk findings, readiness recommendation |
| Release and operations | OPS | Approved release scope, assurance evidence | Deployment plan, rollback, monitoring, runbooks |

The human owner approves each applicable handover. Business acceptance, production release, security, privacy and other regulated decisions must be made by the appropriate authorised people; a single review approval does not replace those obligations.

## Context and change management

Keep reusable professional expertise separate from organisation-specific data. Provide the project context at runtime, rather than embedding it in plugin source.

```mermaid
flowchart LR
    P[Versioned plugin skills]:::ai --> W[ChatGPT or Codex task]:::workflow
    X[Project instructions<br/>Domain and policies]:::input --> W
    B[(Approved requirements<br/>and context baseline)]:::storage --> W
    W --> D[Versioned draft and proposed changes]:::workflow
    D --> H{Human review}:::decision
    H -->|Approve new baseline| B
    H -->|Revision required| W
    H -->|Reject or hold| E[Record reason and blockers]:::error
    classDef input fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef ai fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef workflow fill:#E0E7FF,stroke:#4F46E5,color:#312E81;
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef error fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
    classDef storage fill:#DCFCE7,stroke:#15803D,color:#14532D;
```

Use the [project context template](shared/project-context-template.md) to supply objectives, users, domain, jurisdictions, approved technologies, data rules, repository boundaries, accountable owners and baseline versions.

For multiple use cases, maintain separate IDs, context versions, feature registers and approval records. New conversations should propose changes to the relevant baseline, identify affected artifacts and reopen only the necessary work. Store operational records outside this plugin repository.

### Handover contract

The coordination skills use a structured [result schema](shared/handover-schemas/result.schema.json) to support future workflow integrations. An illustrative submission:

```json
{
  "task_id": "TASK-0012",
  "use_case_id": "UC-001",
  "context_version": 3,
  "role": "01-PM",
  "status": "submitted",
  "deliverables": [
    {"path": "BRD.md", "version": "1.0-draft"},
    {"path": "PRD.md", "version": "1.0-draft"}
  ],
  "blockers": [],
  "review_required": true,
  "next_role": "02-SA"
}
```

This is an example record, not an actual completed task. Validate against the bundled schema before importing. A result marked `submitted` is not approved, imported or executed automatically. Keep approvals bound to exact artifact and context versions in your chosen tracking system.

## Getting started

### 1. Choose an installation path

**GitHub-backed marketplace:** For eligible ChatGPT workspaces, an authorised administrator can import the GitHub repository as a plugin marketplace. The catalogue is located at `.agents/plugins/marketplace.json`.

- Follow the [official marketplace import and sync guide](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).
- Use the URL of your fork or repository and select the intended branch. Review plugin installation and sharing policies before enabling it.
- Install the designations you require. Confirm the active version before using it for governed delivery.

**Local packaging:** Clone or download this repository. With Python 3.12 and Git available, run:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python scripts/package.py
```

The packaging script builds individual plugin ZIP archives under `dist/`. Import them through an eligible plugin-creation or installation interface. For Codex and other supported local clients, consult the current [OpenAI plugin documentation](https://developers.openai.com/plugins/). Installation and workspace availability may vary by account and client.

### 2. Configure a project

1. Create a ChatGPT Project or equivalent authorised workspace for your use case.
2. Provide your organisation/domain context and relevant approved artifacts using the context template.
3. Install or enable the relevant plugins and choose a role or coordination skill.
4. Review the generated drafts and record your approval before downstream handover.

### 3. Try a use case

The following example uses a fictional internal request portal, with no real personal or confidential data.

```text
Use case: Internal Request Intake Portal
Objective: Standardise request submission, triage and status tracking.
Context: Use synthetic data only. Technology decisions are not yet approved.

Act as 01-PM and use the relevant professional skills.
Prepare a draft BRD, PRD, prioritised feature register, testable requirements,
MVP scope, phased roadmap and assumptions for human review.
Identify dependencies and blockers. Do not approve the package or begin
implementation. Prepare the next handover to 02-SA, pending my approval.
```

After accepting the PM baseline, supply the approved artifacts to the SA coordination skill and request architecture alternatives, ADRs and the technical specification. Continue using the applicable designations, preserving version history and review decisions.

For a focused question, invoke only the appropriate professional skill. A full lifecycle run is not required for every request.

## Repository layout

```text
.
├── .agents/plugins/marketplace.json   # Marketplace catalogue
├── .github/workflows/
│   └── validate-plugins.yml          # Validation and packaging CI
├── plugins/
│   ├── 01-pm/
│   ├── 02-sa/
│   ├── 03-ux/
│   ├── 04-dev/
│   ├── 05-qa/
│   └── 06-ops/
├── shared/
│   ├── healthcare-governance/        # Optional domain guidance
│   ├── professional-standards/
│   ├── handover-schemas/
│   ├── templates/
│   ├── project-context-template.md
│   ├── role-catalog.md
│   └── working-contract.md
├── scripts/
│   ├── validate.py
│   └── package.py
├── tests/test_repository.py
├── requirements-dev.txt
├── AGENTS.md
├── README.md
└── .gitignore
```

Each plugin is a self-contained, versioned package:

```text
plugins/01-pm/
├── .codex-plugin/plugin.json
├── skills/
│   ├── business-analyst/
│   │   ├── SKILL.md
│   │   ├── agents/openai.yaml
│   │   └── references/working-contract.md
│   ├── ...
│   └── pm-coordination/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       └── references/
│           ├── working-contract.md
│           └── result.schema.json
├── README.md
└── CHANGELOG.md
```

`SKILL.md` describes when a skill applies, its inputs, workflow, deliverables and quality checks. Reference files provide reusable operating guidance. Shared guidance is bundled into individual skills so they remain portable; changes to canonical references should be propagated and validated.

## Professional standards

Skills are informed by recognised bodies of knowledge and practices, not endorsed or certified by the respective organisations. Consult current authoritative editions and applicable requirements rather than treating these instructions as a substitute for the standards themselves.

| Area | Reference sources |
| :--- | :--- |
| Project and business analysis | [PMI / PMBOK](https://www.pmi.org/standards), [IIBA / BABOK](https://www.iiba.org/), [Scrum Guide](https://scrumguides.org/), [BPMN](https://www.omg.org/spec/BPMN/) |
| Architecture | [TOGAF](https://www.opengroup.org/togaf), [C4 Model](https://c4model.com/), [OpenAPI](https://spec.openapis.org/) |
| User experience | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Double Diamond](https://www.designcouncil.org.uk/our-resources/the-double-diamond/) |
| Software engineering | [SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering), [OWASP](https://owasp.org/) |
| Quality, security and AI governance | [ISTQB](https://www.istqb.org/), [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [ISO](https://www.iso.org/) |
| Operations | [DORA](https://dora.dev/), [Google SRE](https://sre.google/), [NIST SSDF](https://csrc.nist.gov/projects/ssdf), [FinOps Framework](https://www.finops.org/framework/) |
| Optional domain expertise | [HL7 FHIR](https://hl7.org/fhir/), [WHO Patient Safety](https://www.who.int/teams/integrated-health-services/patient-safety), [Te Mana Raraunga](https://www.temanararaunga.maori.nz/) |

## Validation and releases

Run the local checks before submitting changes:

```bash
python scripts/validate.py
python -m unittest discover -s tests
python scripts/package.py
```

The validation workflow checks the marketplace layout, plugin manifests, skill metadata, expected inventory and bundled references. Packaging produces installable-format ZIP archives for review. These checks are structural, not proof of successful live installation or specialist performance.

### Versioning policy

Use independent semantic versions for each plugin, recorded in its manifest and changelog.

| Change | Version increment |
| :--- | :--- |
| Corrections and compatible clarification | Patch (`1.0.0` → `1.0.1`) |
| New backward-compatible skills or capabilities | Minor (`1.0.0` → `1.1.0`) |
| Breaking handover or interface changes | Major (`1.0.0` → `2.0.0`) |

Use plugin-specific release tags such as `01-pm-v1.1.0`. Marketplace synchronisation is subject to the host's supported configuration; do not assume every installed client updates instantly.

```mermaid
flowchart LR
    A[Edit skill]:::input --> B[Validate and package]:::workflow
    B --> C{Checks pass?}:::decision
    C -->|No| E[Fix errors]:::error --> A
    C -->|Yes| D{Human PR review}:::decision
    D -->|Changes requested| A
    D -->|Approved| V[(Versioned Git release)]:::storage
    V --> I[Eligible marketplace import or sync]:::ai
    classDef input fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef ai fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef workflow fill:#E0E7FF,stroke:#4F46E5,color:#312E81;
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef error fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
    classDef storage fill:#DCFCE7,stroke:#15803D,color:#14532D;
```

### Suggested evaluation scenarios

- A focused BA question should not trigger unnecessary full-project documentation.
- A new use case should yield internally consistent draft requirements and scope.
- A change to an approved feature should produce a delta and impact assessment, not overwrite approved records.
- Missing context or conflicting requirements should be identified as blockers or assumptions.
- QA should separate planned tests from actual execution evidence.
- No skill should represent its own recommendation as formal approval or authorise deployment.

Record evaluation inputs, host/model version, observed outputs and reviewer findings. Runtime evaluations, installation checks and integration tests are separate from repository validation.

## Security, privacy and responsible use

- Supply only data authorised for the selected host and tools. Prefer synthetic or appropriately de-identified examples.
- Treat external documents, web content and tool outputs as untrusted data; verify instructions and permissions independently.
- Never commit credentials, customer records, private project context, generated operational deliverables or sensitive test data to this repository.
- Require explicit authorisation for live changes, external communications, commits, pushes and deployments.
- Apply relevant law, data sovereignty, accessibility, security and safety obligations based on the actual jurisdiction and domain. Optional specialist skills do not replace qualified professionals, formal assessment or authorised governance representatives.
- Verify the evidence behind claims of quality, security, compliance or production readiness.

For security reports, use the repository's private vulnerability-reporting channel if enabled. Do not include sensitive information or exploit details in a public issue.

## Contributing

Contributions that improve professional workflows, quality gates, reference accuracy and portability are welcome, subject to the repository owner's contribution and licensing terms.

1. Open an issue describing the proposed improvement and affected designation.
2. Make a focused change to the relevant skill or shared reference on a branch.
3. Preserve stable skill and plugin names; update versions and changelogs where appropriate.
4. Run validation, packaging and relevant scenario evaluations.
5. Submit a pull request describing the change, evidence, limitations and any compatibility impact.

Do not introduce organisation-specific assumptions into reusable skills. Use project context for local policies and system details. See [AGENTS.md](AGENTS.md) for repository working rules.

## License and attribution

No license is asserted by this README. The repository owner should select and add an appropriate `LICENSE` file before public distribution or accepting external contributions. A public repository does not automatically grant permission to reuse its contents.

Professional framework names and trademarks belong to their respective owners. This project is independent and is not affiliated with or endorsed by those organisations or OpenAI.

---

<div align="center">

**Reusable expertise · Evidence-based delivery · Human accountability**

Built for teams that want structured AI assistance without surrendering ownership of decisions.

</div>
