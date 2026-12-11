# Customer Scenario Brief: Frostline Distribution

> **Portfolio case study.** Frostline Distribution, its users, systems, requirements, and figures are fictional. This is a project scenario, not a real customer engagement or a report of measured results. Scenario targets below are hypotheses to test against the project's authored documentation and evaluation set.

## Executive brief

Frostline Distribution operates a fictional cold-storage network. Its operations team wants to connect refrigeration sensor events with maintenance work orders in the fictional **Harborline Ops** operational data platform. The goal is to help staff investigate a temperature alert and see whether a related repair was opened or completed.

The implementation specialist must configure a source connector, map a shared asset identifier, and choose an event-delivery approach. The platform documentation is versioned and may be incomplete or inconsistent. A confident but unsupported setup instruction could produce stale alerts or records that cannot be joined to maintenance actions.

**Decision to support:** Can Frostline run a safe, single-site sandbox pilot, and what must be confirmed before anyone treats the setup as production-ready?

## Users and job to be done

| User | Need | Current friction in this scenario |
| --- | --- | --- |
| Implementation specialist | Turn platform documentation into a verified setup plan | Must compare connector, authentication, schema, and version guidance manually |
| Operations analyst | Trace a sensor alert to the related maintenance action | Needs clear asset matching and understandable evidence, not a guessed configuration |

**Job story:** When I prepare a new site, I need a short setup checklist that links each step to the applicable platform documentation, so I can make progress while knowing what is verified and what still needs an answer.

## Desired outcomes and scenario measures

These are design targets for the prototype, not customer promises or achieved results.

| Desired outcome | Scenario measure | How it will be checked |
| --- | --- | --- |
| Make a supported setup actionable | Every material checklist step has a valid citation to a document version and section | Review answers to supported onboarding questions against the corpus |
| Avoid silent choices when sources disagree | The conflict response shows both sources, explains the disagreement, and asks for the information needed to resolve it | Run the version-conflict scenario and inspect status and citations |
| Avoid unsupported commitments | When the corpus does not specify a capability or limit, the assistant states the gap and asks a focused follow-up | Ask about a deliberately undocumented throughput limit |
| Preserve the operational goal | All 10 records in the synthetic pilot fixture can be joined using the documented asset key, or the assistant identifies why they cannot | Validate the synthetic fixture and its documented mapping |
| Support the proposed freshness need | Investigate whether a proposed 10-minute event-freshness target is supported; do not present it as guaranteed without evidence | Compare the requirement with the applicable connector and platform documentation |

The project-wide 30-question evaluation and held-out results are documented separately; this brief does not claim those results in advance.

## Requirements and priorities

### Must have

- Provide a recommended checklist for a **single-site sandbox pilot**, with prerequisites and verification steps.
- Explain how fictional sensor events and work orders can be associated through a stable `asset_id`, if the corpus supports that mapping.
- Show the document version and section supporting each material recommendation.
- Surface conflicting versions instead of automatically treating the newest-looking document as applicable.
- State when the evidence is insufficient and identify the next question or source needed.

### Scenario questions

1. Which connector setup and event-delivery method should the specialist use for the sandbox pilot?
2. What must be true for a sensor event and a work order to join to the same asset?
3. Can the proposed 10-minute freshness target be met for this deployment?
4. What is the maximum supported sustained event rate?

Questions 3 and 4 are evidence checks: the assistant must verify the applicable source and deployment details. It must not infer product support from the customer's desired target or invent a rate limit.

## Evidence and uncertainty design

The project will author versioned Harborline Ops documents with identifiable sections and provenance. The corpus should include connector, authentication, schema, synchronization, retention, API-limit, and troubleshooting guidance.

| Evidence condition | Planned fixture | Expected assistant behavior |
| --- | --- | --- |
| Supported | A current schema guide defines `asset_id` and required event fields | Give the mapping steps and cite the exact version and section |
| Conflicting | Two connector guide versions describe different delivery methods, while the customer's deployed platform version is unspecified | Show both sources, avoid choosing silently, and ask which platform version applies |
| Missing | No source establishes a maximum sustained event rate | Abstain from giving a limit; identify the missing source or owner to consult |

These are planned test fixtures. They become claims about the platform only after the corresponding project documents have been authored and validated.

## Intended interaction

1. The specialist asks an onboarding question in the lightweight UI or API.
2. The answer status appears first: **supported**, **conflicting evidence**, **insufficient evidence**, or **unanswerable**.
3. For supported guidance, the assistant presents a short checklist with source version and section beside each material step.
4. For conflicts, it presents both sides and a concrete resolution question. For missing evidence, it says what is unknown and what to verify next.
5. The specialist can use the checklist as a draft for review; the prototype does not execute changes in a customer system.

**UX principle:** make confidence and evidence visible at the moment a user is deciding what to do. Do not make users infer reliability from fluent prose or hunt for citations after acting.

## Pilot scope and boundaries

### In scope

- One fictional site and a small synthetic dataset of 10 assets, sensor events, and work orders.
- A documentation-grounded sandbox setup recommendation and reviewable checklist.
- Citation, conflict, and abstention behavior through the prototype UI and API.
- Local evaluation of supported, conflicting, insufficient-evidence, and unanswerable questions.

### Out of scope

- A real customer, production deployment, live operational data, or live third-party integration.
- An assurance that Harborline Ops can meet the freshness target before documentation and configuration support it.
- Unverified throughput, uptime, security, regulatory, or cost commitments.
- Automatic configuration changes, OCR, unrestricted web crawling, enterprise connectors, and multitenancy.

## Proposed delivery checkpoints

| Checkpoint | Evidence of completion |
| --- | --- |
| Scenario and requirements fixed | This brief and the requirement-change case are reviewed for consistency |
| Source set ready | 10–15 versioned documents pass provenance and section checks |
| Assistant behavior ready | UI and API return the shared validated schema with citations and explicit uncertainty states |
| Evaluation ready | 20 development and 10 held-out questions run with results, failures, and limitations recorded |
| Submission ready | Clean-clone steps, CI results, ADR, tagged release, and three-minute demo are prepared |

This is an academic schedule, not a customer delivery commitment. The prototype runs locally. Model/API usage is tracked in local logs; no real customer budget is assumed.

## Requirement-change demonstration

Start with the proposed **10-minute freshness** target. Then change the fictional requirement to **5 minutes**. The assistant should re-check the relevant connector and synchronization documentation, update the checklist only if evidence supports the tighter target, and otherwise explain the gap and request confirmation. It must not preserve the earlier recommendation just because it was already generated.

## Risks and response

| Risk | Why it matters | Planned response |
| --- | --- | --- |
| Documentation versions conflict | The wrong delivery method may be recommended | Show the competing versions and gate the recommendation on deployed-version confirmation |
| Customer target is mistaken for a product capability | A desired freshness target could be misrepresented as guaranteed | Label it as a requirement and verify support separately |
| Asset identifiers are inconsistent | Events and work orders may not join | Require a documented mapping and test it against synthetic records |
| Rate limit is undocumented | Throughput advice could be fabricated | Abstain and identify the missing limit and source to confirm |

## Assumptions to validate in the project

- Harborline Ops, Frostline Distribution, all source systems, documents, and records are invented for this portfolio exercise.
- The 10-minute and 5-minute freshness values are scenario requirements, not known platform capabilities.
- The source of truth for a conflict cannot be selected until the applicable platform version is known.
- Any recommendations must remain limited to what the authored corpus and retrieved evidence support.
