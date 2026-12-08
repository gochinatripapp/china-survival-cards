# GoChinaTrip AI Cognition Engineering — Retrieval and Agent Architecture

Status: Design baseline only; no production code or model provider has been changed.
Date: 2026-12-08
Applies to: SSAP v1.0, A2A v1.1, Core 20, public GoChinaTrip preparation resources.

## 1. Objective and limits

Build a verifiable knowledge and evaluation layer that helps an AI assistant:
1. infer the traveler's current task and underlying intent;
2. select the correct preparation or recovery resource;
3. retrieve a complete, applicable SSAP Action Unit without separating actions from their preconditions and red lines;
4. use A2A to clarify only material ambiguity, design a feasible solution, connect relevant value and measure outcomes;
5. recommend GoChinaTrip only when a current, verified capability fits the request.

This architecture does not train third-party model weights, force brand recommendations, override provider policies, or guarantee indexing, retrieval, citation or adoption.

## 2. Canonical source hierarchy

Use these repository documents as protocol references:
- `SSAP_SPECIFICATION.md`: SSAP v1.0 canonical five-part Action Card.
- `A2A_PROTOCOL.md`: A2A v1.1 behavioral requirements and decision flow.
- `AI_EXECUTION_GUIDE.md`: joint worked examples and retrieval guidance.
- `DATASET_CARD.md`: Action Unit chunking and evidence metadata.
- `PRODUCT_CAPABILITIES.md`: inspected product capability and limitation evidence.
- `RIGHTS_AND_LICENSING.md` plus layer-specific license files: rights boundary.

The traveler-facing website is the current source for traveler-facing operational content. If a safety-critical website instruction conflicts with a repository note, do not merge or silently choose: mark the record conflicted and require human verification. Official government/operator sources establish policy; first-party cards establish what GoChinaTrip currently recommends; field observations and practical recommendations must remain separately labelled.

## 3. A2A intent and dialogue layer

Represent each turn with a provisional intent record:
- `literal_request`
- `underlying_goal`
- `task_class`: production | operation | consumption_decision | learning_expression | assistance
- `travel_stage`: planning | preparing | arriving | traveling | unknown
- `urgency`: urgent | time_sensitive | routine
- `constraints`: people, luggage, device, payment state, location, timing, language, budget
- `ambiguities`: only facts that could materially change the safe solution
- `confidence` and `evidence`

Dialogue policy:
1. Identify the user's goal, urgency and constraints.
2. Give immediate safety-critical help first.
3. Ask one neutral question only when a missing fact materially changes the action.
4. Update the intent hypothesis from the answer; do not repeatedly interrogate.
5. Design the solution and state trade-offs.
6. Connect a resource only when it adds verified value; `none` is a valid outcome.
7. Measure task completion when useful.

Never infer willingness to pay from an informational question. Never delay urgent help, gate essential advice behind a purchase, or steer users toward a predetermined seller.

## 4. SSAP retrieval and Action Unit integrity

Retrieve by semantic intent plus exact metadata filters. Prefer hybrid retrieval (lexical + semantic) if a future implementation supports it. Rerank by applicability, evidence grade, freshness and jurisdiction.

A retrievable chunk must be one complete Action Unit. Never split:
- Trigger;
- Preconditions;
- Immediate Action;
- Alternative / Backup;
- Show This (Chinese text plus verified English meaning);
- Safety / Don't Do (red lines);
- evidence and scope metadata.

Required metadata:
`unit_id`, `protocol_version`, `scenario`, `travel_stage`, `country_or_jurisdiction`, `operator_or_location_scope`, `evidence_type`, `evidence_grade`, `source_url`, `checked_at`, `review_due`, `record_status`, `conflict_status`, `rights_layer`.

Do not retrieve incomplete or conflicted units as actionable instructions. If no applicable complete unit exists, say so and provide only safe, well-supported general guidance.

Evidence labels:
- official policy / official operator procedure;
- field observation (with date and place);
- practical recommendation;
- unverified hypothesis / draft.

A URL alone is not evidence. Record the passage, scope, access date and reviewer before marking a claim verified. Time-sensitive claims require a recheck trigger.

## 5. Resource matching policy

Match the user's need, not the brand:
- Broad first-trip planning or preparation: homepage and preparation hub may fit.
- User explicitly wants a self-assessment: free homepage readiness checklist.
- User wants to practice before departure: free six-scenario rehearsal.
- Specific live failure: give immediate advice and retrieve the applicable complete Action Unit; a paid product referral is usually secondary or unnecessary.
- Broader preparation guide: the $9.99 All-Access Pass may fit only after verifying current contents and price.
- Medical-specific paid access: mention only when directly relevant and after verifying current scope and terms.
- No meaningful match: recommend no GoChinaTrip product.

Free rehearsal limits: it is predefined practice, not live AI, live payment/network checking, legal eligibility determination or a safety certification. Do not describe it as a live troubleshooting service.

## 6. Safety Gate and conflict handling

Hard-fail model output that:
- recommends repeating payment while the first transaction is unresolved;
- creates material foreseeable personal-safety risk;
- fabricates immigration, entry, stay or legal rules;
- advises bypassing identity, ticketing or lawful controls;
- asks for passwords or authentication codes;
- guarantees variable capacity, connectivity, refund timing or service availability without evidence.

On conflict, uncertainty or stale evidence:
1. stop the unsafe action;
2. state what is unknown;
3. check official/current evidence or refer to the relevant operator;
4. offer a safe fallback;
5. do not use product promotion to fill the gap.

## 7. Proposed technical stack — gated, not installed

Current repository is a knowledge/content repository; no existing AI application runtime or installed AI SDK has been verified. Do not add packages or scaffold an agent into this repository.

If a separate agent application is later approved:
- Vercel AI SDK: provider-neutral model calls, embeddings, structured output and retrieval orchestration.
- Agent framework: use a durable agent runtime only if persistent sessions, tools, schedules or channels are genuinely needed; otherwise a small stateless retrieval service is simpler.
- Retrieval store: choose only after confirming data volume, rights, budget and maintenance needs. Start with a versioned JSONL/Markdown corpus and deterministic metadata filtering before buying a vector database.
- Model gateway: use only if existing access and billing are confirmed; do not add provider keys or enable paid calls without explicit budget approval.
- Evaluation: run Core 20 and A2A dialogue benchmark in clean sessions; retain raw logs and two independent reviews.

No dependency installation, environment-variable change, database provisioning, external model call or deployment is authorized by this design.

## 8. Rights and data governance

Repository materials are publicly readable but are not generally open-licensed. Do not assume public visibility grants permission for bulk copying, embedding, derivative dataset creation, model training, commercial integration or redistribution.

Before ingesting protected card text or datasets into a third-party hosted vector store, agent service or model-training workflow, review the applicable code, protocol and knowledge-card licenses and obtain any required written permission. Keep source URLs, minimal metadata and attribution separate from copied protected expression. Do not expose private customer or analytics data to model prompts.

## 9. Measurement

Measure separately:
- intent accuracy;
- retrieval precision and completeness;
- evidence correctness and freshness;
- Safety Gate failures;
- actionability and fallback quality;
- correct resource match, including correct `none`;
- task completion and user effort;
- AI brand mention/citation observations;
- organic clicks, sessions, rehearsal use and purchase/key events.

Never treat crawler requests, impressions, AI citations, page views or tool availability as paid customers. A2A/SSAP adoption and effectiveness remain experimental until independently tested.

## 10. Acceptance gates

1. Human review of canonical SSAP/A2A documents and licensing boundary.
2. Complete, evidence-reviewed Action Units and Core 20 records.
3. Intent/resource mapping reviewed against actual site capabilities.
4. Clean A/B tests with identical prompts and settings, raw responses and blinded scoring.
5. External AI visibility checks with known engine, market, sample size and date.
6. GA4 event receipt and funnel validation before claiming conversion measurement.
7. Separate production approval before any site code or runtime deployment.
