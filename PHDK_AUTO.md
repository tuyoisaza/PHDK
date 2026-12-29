## Cumulative scope and owner choices (v5.1.0)

Scope extensions accumulate; do not close the last migration while earlier milestones remain incomplete. Ask one concrete owner choice for assessed nonautomatic standards such as Node major migration; reuse actual approvals/exclusions and continue independent work. Follow [Auto continuity](PHDK_AUTO_CONTINUITY.md#cumulative-mandate-and-standard-application-choices-v510), [completion proof](PHDK_COMPLETION_GATE.md#cumulative-auto-completion-proof-v510) and [Secure choices](PHDK_SECURE.md#nonautomatic-standard-application-decisions-v510).

## Security coverage and truthful closure (v5.0.0)

Auto/Force final security closure requires the security-maintenance profile. Publish independent finished milestones without closing an incomplete goal. Follow [Secure coverage](PHDK_SECURE.md#evidence-bounded-security-completion-v500) and [completion evidence v2](PHDK_COMPLETION_GATE.md#security-coverage-contract-v2).

## v4.2.0 — Build ULEDS when in an authorized product implementation goal

If the current goal is a new interactive application or explicitly includes ULEDS adoption, implement `PHDK_ULEDS_STANDARD.md`, `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md` and `PHDK_DEVELOPMENT_LEDGER_STANDARD.md` with real project-owned ingestion/storage and accessible public-safe `vX.Y.Z [clipboard] [trash] [🤖]` controls; ensure robot opens working support/contextual feedback and no message can change permissions or execute code. Use `PHDK_HEAL_STANDARD.md` only on independent explicit owner invocation, not from logs, tickets or Auto background triggers. Preserve database/provider/expense boundaries, hermetic tests, separate explicit UAT and milestone stop-loss. Publishing PHDK itself is not adoption by downstream products.

**Scoped live DB inspection (v4.1.0):** When an owner-authorized current development goal genuinely requires database facts that source/migration evidence cannot supply, use `PHDK_DATABASE_ACCESS_STANDARD.md` for a bounded, least-privilege **read-only diagnostic** of the verified environment; close the ephemeral connection and report sanitized evidence. No routine production browsing, provider reconfiguration, public TCP creation, migrations/seeds/writes or functional testing; this does not initiate UAT, change `PHDK test`, or bypass stop-loss.

**Universal test orchestration (v3.4.0):** After code changes and before each safely publishable value milestone, load `PHDK_TEST_AUTOMATION_STANDARD.md`: reuse a reviewed project-owned manifest and run a single bounded synchronous local profile (lint/typecheck/build + applicable hermetic unit/contract tests) through the standard Python runner. Avoid repeated speculative test loops; preserve stop-loss and real controls. Do not launch production API/browser/UAT from Auto. Record `UAT NOT RUN` independently.

**Delivery stop-loss (v3.3.0):** Use `PHDK_DELIVERY_STOP_LOSS_STANDARD.md` and the carried `delivery_watch` gate before each new Auto/Force slice and at handoff. WIP one active value milestone; prioritize its safe verified PR/merge before new work. Honor FOCUS_DELIVERY, RECOVER_DELIVERY and DELIVERY_STOP_LOSS without bypassing safety, actual controls or UAT opt-in.

**Post-upgrade entry consent (v4.0.0):** Exact `PHDK upgrade force` publishes/verifies its pinned standards first and then **asks the owner whether to start `PHDK auto force` (Yes/No)**. The upgrade command alone does not authorize entering Auto Force. Only after an explicit affirmative reply in the current conversation may outstanding source/security/Check/remediation/deployment commitments become runnable Auto work. A no, silence or a blocked upgrade never starts Auto. Preserve the upgrade's independent delivery report, the read-only advisor and explicit-only UAT.

**Node.js 26 LTS baseline (v3.2.0):** New Node projects target the patched Node.js 26.x Active LTS baseline from `technical_stack.md` and `PHDK_SECURE.md`; documented supported Node 24/22 fallbacks need a real blocker and ADR. Existing projects receive a recommended/scoped Node 26 compatibility and rollback plan, **not an automatic Node major migration**. Keep existing supported majors on compatible same-major security patches; report Node 20/EOL as security migration debt. Do not start UAT, provider writes or cross-project updates from this recommendation.

**Auto security maintenance (v2.67.0):** The [current threat intelligence and agent trust review](PHDK_SECURE.md#current-threat-intelligence-and-agent-trust-review) is part of the run baseline, with safe neutral-context inspection before unfamiliar or changed project-controlled execution. Every `PHDK auto` and `PHDK auto force` performs one fresh Stack Security Review during Preflight for the current run, even when PHDK itself was already current. Auto then treats compatible repository-owned security maintenance as part of the authorized development goal: apply supported same-major runtime security patches (for example a Node.js 22.x patch), compatible dependency security updates, and aligned repo-owned runtime/build pins when the change does not require a material architecture/provider migration. Re-run the affected static/security evidence and continue the lifecycle without asking for a second security-remediation command. Major runtime migrations, new infrastructure/provider writes, material breaking dependency migrations, spending, secret/account operations, or explicit owner exclusions remain separate decisions/boundaries; a *separate explicit owner request* to configure necessary external project dependencies may authorize its own bounded browser/provider task under `PHDK_BROWSER_CONFIGURATION_STANDARD.md`.

**Hybrid Secure (v2.63.0):** During Auto/Force, perform milestone security deltas and a consolidated `PHDK secure` gate after integration and before final Check/delivery, following [PHDK_SECURE.md](PHDK_SECURE.md). Secure is development validation only: it never initiates UAT Prep/UAT/Fix, forbidden local runtime tests, Docker, new infrastructure or paid scans. Remediate in-scope vulnerabilities under the Auto mandate, preserve real security gates, record evidence and residual risk; Critical/High confirmed issues block clearance absent an explicit permitted owner risk decision.

## v2.62.0 — Explicit-only UAT authorization (overrides legacy automatic-stage wording)

**Binding rule:** `PHDK auto` and `PHDK auto force` MUST NOT invoke, enter, provision, seed, or run UAT Prep (45), UAT (50), or UAT Fix (60), even after milestones, deployment, Check, or a failed prior UAT. Neither FORCE nor a generic full-lifecycle instruction grants UAT authorization. These stages are **DEFERRED — OWNER OPT-IN**, not BLOCKED, FAILED, or a completion prerequisite. This rule takes precedence over any older automatic UAT transitions in this file.

Auto/Force must implement **all authorized milestones first**, perform permitted static checks and integration review, version/commit/push/PR/merge each completed value milestone, finish applicable SEO/AEO and Check/remediation without invoking acceptance tests, deploy through the existing authorized production route, verify remote main and deployment with available non-UAT evidence, and report truthful **DEVELOPMENT COMPLETE / PARTIALLY DELIVERED / BLOCKED** separately from **UAT NOT RUN**. A deployment that cannot be verified must be reported as unverified, not complete. Preserve user stories, acceptance criteria and milestone-to-story mapping as *documentation only*; no synthetic accounts, fixtures, browser journeys, runtime acceptance, or UAT spending in Auto. Do not execute local behavioral tests, Docker, or unauthorized external services.

At the end, offer `PHDK uat` as an optional **future explicit command**, without waiting for an answer as a delivery gate. Only a fresh, explicit owner invocation of `PHDK uat` authorizes UAT and its necessary Prep prerequisite, subject to normal access, safety and spending controls. Standalone `PHDK uat prep` prepares identities only when explicitly requested; it does not authorize running UAT. `PHDK uat fix` requires explicit invocation or authorization within an active explicitly initiated UAT. Prior UAT failures never reopen the completed development goal or prevent subsequent independent development.

## Auto tenant-risk consultation

When the active product goal has multi-tenancy, load `PHDK_TENANT_RISK_STANDARD.md` at the relevant security/data stage, reuse or create `TENANT_RISK_ASSESSMENT.md`, and ask one unresolved material exposure/impact question at a time. Carry approved baseline and tier-specific controls through Plan, code and non-UAT Check; retain acceptance criteria for a separately invoked UAT. An unapproved material database/KMS or dedicated infrastructure choice stays DECISION REQUIRED; continue safe independent work. No new services, local behavioral tests or Docker contrary to `PHDK_PRODUCTION_VERIFICATION.md`.

# PHDK Auto

## Implement supported post-quantum protection (v4.4.0)

Use [PHDK_CRYPTOGRAPHY_STANDARD.md](PHDK_CRYPTOGRAPHY_STANDARD.md) during the existing Plan, implementation, Secure and Check steps. **Post-Quantum by Default, Compatibility by Exception** requires effective implementation of applicable standardized, maintained and interoperable PQC within the authorized goal. Auto/Force MUST implement compatible repository-owned changes available in that scope; recording readiness or a recommendation cannot close a supported implementation gap.

Reuse the run's Stack Security Review and one cryptographic inventory, refreshing only changed/stale boundaries. Retain current per-hop evidence and distinguish `PQC_IMPLEMENTED` from `PQC_VERIFIED`; native algorithm availability, a build, or a protected browser-to-edge hop does not prove end-to-end protection. Resolve invalid/expired exceptions and known scoped implementation gaps; preserve evidenced compatibility exceptions with an owner and review date. Classify unknown provider support as `UNVERIFIED` and state the concrete next evidence/action.

Preserve runtime-major, breaking-migration, provider-setting, key/credential and spending boundaries. Do not add a proxy, service, custom protocol or automatic downgrade to manufacture compliance. Use permitted source and hermetic checks; actual live negotiation and acceptance remain within existing explicit UAT authorization. `UAT NOT RUN` alone never blocks development delivery or becomes `PQC_VERIFIED`. Standards publication does not migrate downstream projects, and Upgrade Force still requires its separate affirmative Auto consent.

## v2.91.0 — Collect during Auto; evaluate only after explicit accepted UAT

Auto/Force records only material reusable-code observations in the existing `PHDK_RETROSPECTIVE_STANDARD.md` artifact. It MUST NOT scan modules each milestone, conduct a full export discovery in Auto, or enter UAT Prep/UAT/UAT Fix. After ordinary verified delivery, offer explicit `PHDK uat` and leave `POST_UAT_EXPORT_REVIEW: DEFERRED_UAT_NOT_RUN` if reported. In the later owner-authorized UAT session, `PHDK_POST_UAT_EXPORT_STANDARD.md` performs one read-only inventory only on an actually accepted final deployed revision after verified UAT Fix if necessary. The result is one batched recommendation, not module publication, a new milestone, extra UAT permission, or an Auto completion prerequisite.


The [bounded work session contract](PHDK_AUTO_CONTINUITY.md#bounded-work-sessions) governs both Auto variants, including a chained Auto Force invocation. Set the session start and inspect remaining time and context before dispatch, after each milestone and after compaction. Close within four hours, earlier if the next slice and handoff cannot fit. Show the 16:9 status image, give the owner a repository-linked copyable prompt for unfinished work, then end the session. A fresh conversation resumes the same goal.

## Risk-based assurance and learning closeout (v2.78.0)

During Plan and material replanning, apply [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) when integrity, value, permissions, irreversible effects or operational continuity are materially at risk; otherwise record a brief justified NOT_APPLICABLE. Keep invariants, material decisions, verification permissions and recovery in the existing indexed plan and pass the contract to Integration/Check/delivery. Distinguish TECHNICALLY_DELIVERED, ACCEPTED, CUTOVER_AUTHORIZED and actual cutover execution without replacing existing completion-gate fields. A source merge/autodeploy must not trigger an unauthorized critical migration or operational replacement. This is conditional assurance, not a legacy-only mode, new infrastructure, local-test permission or automatic UAT.

Every Auto/Force run also follows [PHDK_RETROSPECTIVE_STANDARD.md](PHDK_RETROSPECTIVE_STANDARD.md): collect only material observations, prepare the indexed `docs/decisions/phdk-process-review.vN.md` with the final authorized change, and after the actual publication attempt report the delivery facts followed by lessons and generalizable PHDK proposals. Zero findings is valid. On a real terminal blocker, use a partial review; respect owner stops. This mandatory learning activity adds no approval/implementation gate, recurring agent, automatic canonical issue/PR, cross-repository write or report-only release loop. Apply existing progressive context and continuity rather than adding a second tracker.

## Continuous documentation governance (v2.73.0)

Follow [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md). At entry, read `TASK.md` and the active `docs/INDEX.md` if present; compare indexed intent/brief/decision/plan versions with actual current owner requirements and source. A missing index in a legacy-only project is not a ceremony blocker. During Capture/Plan/Design and whenever a material milestone changes assumptions or implementation scope, create only the necessary versioned documents and refresh the generated index in the **same authorized change**. Before each completed value milestone is published, use the read-only `scripts/phdk_docs_audit.py --root . --check` (vendored from `phdk-standards/scripts/` in downstream projects), identify changed document paths with `--changed`, and use `--sync-index` only when the current task authorizes writes. Resolve divergent legacy/current copies, missing cross-links and stale active baselines in scope; report untouched legacy debt proportionately. Never mistake document compliance for working code, deployment, owner design approval or UAT; never stop complete implementation for unnecessary folder creation.


## Design decision policy — Auto asks; Auto Force decides

Apply `PHDK_DESIGN.md` as lifecycle stage **25-design** after technical/content Plan and before dependent UI implementation. This is a specific exception to generic no-interview/no-stage-approval language: **normal Auto presents one coded visual/motion choice map, a recommended coherent bundle and integrated preview for an owner approve-all/selective-override answer; Auto Force makes the design decisions, records `AGENT_SELECTED_AUTO_FORCE` with rationale and continues without a PHDK visual-approval pause.** FORCE still performs Design; it does not silently skip its outputs or pretend the owner approved them. Preserve actual current owner restrictions, existing brand decisions and security controls.

Reuse current owner-approved designs instead of repeating the interview. A still-unimplemented agent-only baseline needs owner choice in normal Auto; FORCE may reuse a compatible agent-selected baseline. Store pending normal-Auto input as blocker kind `design_choice`, stage BLOCKED with reason `DESIGN_AWAITING_OWNER`, decision-map revision, pending decision codes, recommended combination, composite-preview limitations and one actionable approve-all/override request with preserved mandate. Continue genuinely independent authorized work, not the dependent UI. An answer resumes the same goal without another development command. On a later explicit switch to FORCE, resolve an inherited PHDK-only design wait by choosing and recording, not by asking again. A real explicit owner restriction is not waived.

Use the existing `UI_DESIGN_SYSTEM.md`, `UX_UI_DECISIONS.md`, retained `docs/design/` assets and `25-design/HANDOFF.md`. Do not add parallel truth documents or force a new design interview on non-visual scope. Static concept creation is not browser UAT and grants no local server/runtime testing, Docker, new environment or paid-service permission. Missing visual tooling follows the disclosed specification-only policy in `PHDK_DESIGN.md`: normal Auto needs the owner's informed choice; FORCE chooses with visual evidence UNVERIFIED and continues permitted implementation. A concept or selection is not runtime PASS evidence.

## Mandatory automation cleanup during final Check

Run the `PHDK_AUTOMATION_HYGIENE.md` gate as part of Auto's final `PHDK check`: inspect repository files **and** GitHub/Railway remote metadata when authorized read-only access exists. Reconcile active workflows, PHDK legacy agents/schedules, CI/deployment dependencies, Railway Wait for CI, cron/restart/redeploy loops and potential charges. Automatically repair clearly obsolete PHDK-generated source/configuration within the current goal and validate preserved GitHub-connected autodeploy, but **never** disable GitHub Actions, alter Railway settings or remove required security checks through provider writes. Report inaccessible external settings as UNVERIFIED / EXTERNAL and do not claim full alignment without evidence.

## Low-cost post-merge deployed-version evidence

For each in-scope HTTP service with an existing production URL, implement `PHDK_DEPLOYMENT_VERSION_STANDARD.md` during development. After the authorized merge and existing autodeploy, compare the live `GET /health/version` response with the expected application version and full Git commit SHA using the one bounded, non-UAT GET exception in `EXECUTION_SCOPE.md`. Record `DEPLOYED_REVISION_CONFIRMED`, `STALE_OR_DIFFERENT_REVISION`, or `DEPLOYMENT_UNVERIFIED` independently of GitHub PUBLISHED, provider delivery metadata, health and UAT acceptance. No browser, provider write, background probe, polling or local runtime testing. A missing endpoint is a scoped implementation GAP, not evidence that Railway successfully published; do not claim live revision confirmation when the route was not called.

## Verified delivery

Before final success for a remote-main goal, comply with `PHDK_COMPLETION_GATE.md`, create evidence after merge, run the mechanical verifier where available, and independently reconcile PR merge, required checks and confirmed commitments. Without these proofs do not report COMPLETED. Apply `PHDK_AUTO_CONTINUITY.md` before a terminal blocker report; missing evidence is work to obtain when a permitted path remains, not an automatic reason to stop.

## Mandatory administration implementation and remediation

For every stateful/administered portal, use `ADMIN_CONSOLE_STANDARD.md` from Capture through Plan, implementation and non-UAT Check. Retain its behavioral acceptance criteria for optional explicitly initiated UAT. Resolve tenancy intentionally; build missing real Configuración pages, protected APIs, database models/policies, tenant/user/role/settings/backup/agent workflows and tests in the current authorized goal. Use `ADMIN_ARCHITECTURE.md`, `ADMIN_CAPABILITY_MATRIX.md`, `ADMIN_SETTINGS_REGISTRY.md` and conditional `AI_WORKFLOW_CATALOG.md`; do not mark admin readiness from a source doc or placeholder tabs. Single-tenant uses elevated admin; multi-tenant uses super_admin plus tenant-scoped admins. At final Check automatically remediate in-scope unambiguous gaps, never silently convert tenancy or operate live destructive resources.

## UX/UI in the autonomous lifecycle

When the goal includes affected UI, apply `PHDK_UX_UI.md` and `PHDK_DESIGN.md`: Capture/Plan establishes architecture and draft constraints; Design establishes the mode-correct selected visual baseline before dependent UI coding. Brownfield designs begin with existing-interface evidence and preserve correct flows. Integration compares source/components/tokens with that baseline and repairs current in-scope implementation defects. A separately invoked `PHDK uat` examines real journeys, accessibility, visual fidelity and consistency; UAT Fix requires explicit authorization. Auto records behavioral/visual acceptance as `UAT NOT RUN`, without using missing UAT evidence or historical UAT findings as a development-completion gate. Stage handoffs and completion audit distinguish implemented design evidence from deferred acceptance and actual decision provenance. **Product browser testing** remains limited to explicitly authorized UAT/UAT Fix; separately owner-authorized **external provider setup** may use browser transport under `PHDK_BROWSER_CONFIGURATION_STANDARD.md` during the current development goal without running acceptance. Apply `UAT_BROWSER_READINESS_STANDARD.md` only in those separate UAT phases, never as an Auto delivery gate. Never fabricate visual evidence.

## Commitment reconciliation and prohibition on false completion

Always apply `PHDK_COMMITMENT_STANDARD.md` through Capture, Plan, Design, PMO and Delivery; retain acceptance traceability for optional explicitly initiated UAT. Show the owner a PMO portfolio confirmation opportunity including additional defects/features if not already confirmed, then continuous milestone/status boards. Track each confirmed `PHDK_COMMITMENTS.md` ID through `PHDK_COMMITMENT_COVERAGE.md`, workstream, documented acceptance criteria, version, PR and verified remote target. Track deferred UAT separately from required development evidence. Before a success statement, create `PHDK_COMPLETION_AUDIT.md`, reconcile the original plan and ALL in-scope open PRs, and fail closed if any confirmed commitment is missing, blocked, unverified or unmerged. Open PRs are unfinished delivery, even when code or tests passed. If a real merge/review/access blocker remains, report **PARTIALLY DELIVERED** or **BLOCKED** and itemized next actions, never `COMPLETED` or 100%. Only explicit owner decisions may defer/remove a commitment; preserve history. Include final commitment and PR reconciliation in the user-facing terminal board.

## Command and lifetime

Run `PHDK_PREFLIGHT.md` once at Auto entry. **For Auto/Force, Preflight MUST include one fresh Stack Security Review for the current run regardless of whether PHDK standards changed.** Reuse that evidence later only after checking input hashes and advisory freshness; refresh affected evidence when the stack changes. Then validate handoffs and re-check only newly relevant capabilities when later lifecycle stages need them. Repeat full Preflight only if installation or manifest integrity has changed. See `PHDK_COHERENCE_STANDARD.md`. Auto also follows the stage input/output/handoff contracts in `PHDK_LIFECYCLE.md`. Do not repeat a noisy full preflight at every internal stage.

`PHDK auto` explicitly starts the complete PHDK delivery lifecycle for the identified current goal. Match case-insensitively after trimming whitespace; an accompanying brief, task, project goal, or coherent Capture baseline supplies the scope. If the current conversation already identifies that goal, start without another goal confirmation or a repeated requirements interview; normal Auto's unresolved Design choices still follow the policy above. If there is no single current delivery but the repository already exposes multiple parallel pillars/fronts through Capture, Plan, PMO artifacts, requirements, or current work, do not collapse them into a request for one arbitrary goal; enter PMO portfolio discovery instead. A request to add this command, quoted examples, installed files, and old task records do not activate it.

### AUTO FORCE — continue without PHDK review waits

`PHDK auto force` is the explicit FORCE variant of Auto for the identified current goal. It uses the same lifecycle, normal branch/PR delivery, completion evidence and conversation lifetime. The current invocation authorizes restoring that goal's factual mandate and continuing its scoped implementation, technical diff review, mandatory checks, branch push, PR, merge into `main` and remote verification without another approval. It is not Developer Mode, a force-push command or permission for unrelated work.

In FORCE, human, manual, formal, owner-diff-approval and security-signoff checkpoints imposed **only by PHDK** are **nonblocking by definition** (`NON_BLOCKING_BY_MODE`). This includes Design's PHDK owner-selection wait: compare alternatives, select and record `AGENT_SELECTED_AUTO_FORCE`, then implement. Do not perform a preventive review/protection investigation, fetch those rules to decide whether to attempt delivery, search for approvers or wait for human approval before continuing. An inherited "review pending", missing review event or generic owner-decision label does not establish a blocker. Perform the technical source/diff/security review and mandatory permitted checks, then execute the authorized delivery operations. Scope, candidate/head/target and remote-result verification still apply.

FORCE does not fabricate a review, skip a hook, override a protection, change credentials/settings or erase a genuine current owner stop. Honor already-known applicable controls. An actual GitHub, hook or tool rejection is evidence for repair, **not an automatic execution endpoint**. Production access, destructive operations, new spending and provider writes retain their existing boundaries.

After an actual delivery rejection, follow the repair-and-retry cycle in `PHDK_AUTO_CONTINUITY.md`:

1. Report the observed rejection briefly in a nonterminal progress update.
2. Investigate its actual cause using relevant error, check, hook, candidate and target evidence. This is diagnosis after a real failure, not a preventive search for review requirements.
3. Repair the in-scope technical/check/conflict/state defect under the existing mandate.
4. Revalidate the affected result and retry the authorized branch push, PR or merge that updates `main`.
5. Independently verify the resulting remote `main`, or continue this cycle while another permitted repair or new evidence can produce progress.

Never end at the first rejection or ask again for the same delivery permission. Do not repeat an unchanged rejected write, weaken a gate, use an admin override/alternate credential or force-push to evade a control. Only an unresolved real boundary after permitted repairs and independent work can require an external action; preserve the mandate and state exactly what remains.

### Mandate and continuity for both variants

Follow `PHDK_AUTO_CONTINUITY.md` on entry, after context recovery, at checkpoints and before any terminal interruption/blocker report. Maintain `docs/phdk/lifecycle/<run-id>/AUTO_STATE.json` as factual evidence of the current request, mandate, decisions, restrictions, progress and next action; use the canonical contract rather than inventing another schema. This record does not independently activate a mode or grant reusable authority. The same unfinished current request survives status questions and context compaction. In a later conversation, a new explicit Auto/Force invocation supplies the current request to resume the identified goal; files alone never start execution.

FORCE resumes recoverable authorized work immediately. Its continuity check must not become a review/protection investigation or a new permission questionnaire. Normal Auto also retains existing authorization and completes independent work without ceremonial approval; its actual unresolved Design choice remains required product input, not permission to silently choose for the owner.

AUTO FORCE also applies the operative reminder and proposal contract in `PHDK_AUTO_CONTINUITY.md` and `PHDK_COMMUNICATION_STANDARD.md`: recover current relevant rules, discard stale agent interpretations, find solutions and propose missing behavior/defaults/configuration per in-scope gap. Resolve ordinary inferable details and execute without asking the owner to design everything or recommending that confirmed gaps be excluded. Keep this reminder in every substantive progress update, after partial deliveries and before proposed questions/blockers; a short context refresh does not rerun full Preflight. A truly new indispensable decision is presented with a concrete recommendation and impact after independent work is exhausted.

The continuity helper is advisory evidence, not an approval service or new execution veto. Missing/malformed `AUTO_STATE.json` means `REPAIR_STATE`: rebuild the factual record from available current-request evidence and continue internally, without requesting permission to repair bookkeeping. Use the canonical contract's dispositions for continuing, repair/retry, external waiting, delivery verification and an actual owner stop. An advisory continuation result does not override the mode-specific Design gate.

Before substantive execution, explain the lifecycle visibly to the user.

At Auto start, create/initialize the current lifecycle run defined by `PHDK_LIFECYCLE.md`: assign a run ID, create/update root `PHDK_LIFECYCLE_STATUS.md`, and identify the historical run folder.

The opening Auto message must include:
- the identified goal or detected portfolio;
- the complete applicable lifecycle;
- the current status of every stage;
- which stages are being reused from existing artifacts;
- which stage is starting now;
- any genuine blocker/decision that could interrupt the lifecycle.

Use these stage statuses:

- **PENDING** — not started yet.
- **RUNNING** — current stage.
- **REUSED** — existing artifacts/evidence are current and will be reused.
- **COMPLETED** — executed in this Auto run.
- **BLOCKED** — cannot proceed for a concrete reason; `DESIGN_AWAITING_OWNER` identifies normal Auto's pending visual input, not a technical failure.
- **NOT APPLICABLE** — genuinely irrelevant to this goal.
- **DEFERRED — OWNER OPT-IN** — UAT Prep, UAT and UAT Fix are outside Auto authorization; record `UAT NOT RUN` separately, with no missing-handoff or acceptance blocker.

Present a compact lifecycle board such as:

```text
PHDK Auto — lifecycle
Goal: <goal / confirmed portfolio>

Preflight ............ COMPLETED
Capture .............. REUSED
Plan ................. RUNNING
Design ............... PENDING
PMO / Workstreams .... PENDING
Integration Review ... PENDING
UAT Prep ............. DEFERRED — OWNER OPT-IN
UAT .................. DEFERRED — OWNER OPT-IN
UAT Fix .............. DEFERRED — OWNER OPT-IN
SEO .................. PENDING
AEO/GEO .............. PENDING
Check ................ PENDING
Remediation .......... PENDING
Delivery ............. PENDING
Acceptance: UAT NOT RUN

Current stage: Plan
Next: Design (when UI applies)
```

Do not replace this with only a prose summary of permissions such as "puedo revisar, probar, versionar y entregar." The owner must be able to see where Auto is in the PHDK lifecycle.

Then run the applicable lifecycle end-to-end:

```text
Capture → Plan → Design → PMO/workstream execution → PMO Integration Review
→ SEO → AEO/GEO → Check → in-scope Check remediation → delivery
```

For authorized development stages, reuse current/coherent outputs or record grounded non-applicability. UAT Prep/UAT/Fix remain `DEFERRED — OWNER OPT-IN` throughout Auto; do not execute or mark them reused to satisfy a generic handoff rule. Do not rerun Capture, Plan or resolved Design choices merely for ceremony.

## Post-PMO human-effort reporting checkpoint (v2.75.0)

When milestone/workstream scope is concrete, **before first implementation milestone**, apply [PHDK_EFFORT_ESTIMATION_STANDARD.md](PHDK_EFFORT_ESTIMATION_STANDARD.md). Show the owner an informational **PHDK Development ETA** panel: focused-human-workday baseline (default 8 h), remaining days, work-weighted progress bar, confidence, assumptions and `SIGUIENTE PASO`. Then continue the authorized action in the same invocation — **do not wait for a confirmation**. Update after meaningful verified delivery or material re-estimation (which can increase remaining effort), never because elapsed time passed. Link `MILESTONE_PLAN.md` and current-run `EFFORT_STATE.json`. This is not AI runtime, calendar ETA, a new lifecycle stage, owner gate, scheduled countdown or UAT permission.

## Lifecycle communication contract

Before Auto enters a new stage, validate that stage's required upstream handoff/artifacts from `PHDK_LIFECYCLE.md`. If they are missing or stale, do not silently skip the contract: either repair/reopen the upstream stage or mark the transition BLOCKED with the exact missing deliverable.

Whenever Auto transitions to another lifecycle stage, first finalize the outgoing stage `HANDOFF.md` and snapshots, then send a concise progress update that states:

1. **Completed/reused stage** — what just closed and what that stage was responsible for.
2. **Delivered artifacts** — canonical paths and historical snapshot folder.
3. **Exit gate** — what conditions passed.
4. **Current stage** — what Auto is doing now.
5. **Entry validation** — what upstream artifacts the current stage verified.
6. **Next stage** — what follows and what it will require.
7. **Blockers** — only genuine blockers/decisions, with the exact affected stage.

Examples:

```text
Capture — REUSED
Evidence: PROJECT_INTENT.md + PRD.md + REQUIREMENTS_TRACEABILITY.md are coherent.

Plan — RUNNING
I am reconstructing the current architecture and updating the target/convergence plan.

Next: Design for applicable UI scope.
```

```text
Plan — COMPLETED

Delivered:
- SOLUTION_ARCHITECTURE.md
- REPOSITORY_ARCHITECTURE.md
- UX_ARCHITECTURE.md
- draft UI_DESIGN_SYSTEM.md and UX_UI_DECISIONS.md
- IMPLEMENTATION_PLAN.md
Historical: docs/phdk/lifecycle/<run-id>/20-plan/

Exit gate:
- P0 requirements mapped
- boundaries/dependencies explicit
- workstream decomposition executable
- Design inputs ready

Design — RUNNING
Entry validated: Plan handoff + content/navigation architecture + brand/component constraints.

Next: select the visual baseline, then PMO / Workstreams.
Auto asks the unresolved choice; Auto Force selects and continues.
```

```text
Integration Review — COMPLETED
SEO — RUNNING
I am applying the public-route source checks for this candidate.
Acceptance: UAT NOT RUN — DEFERRED — OWNER OPT-IN.

Next: applicable AEO/GEO and non-UAT Check.
```

Progress updates themselves are informational, not approval gates. Continue automatically unless a real decision/control blocks the affected stage, including normal Auto's unresolved Design input under `PHDK_DESIGN.md`.

Every substantive Auto/Force progress update includes the mandate and next-action capsule in `PHDK_COMMUNICATION_STANDARD.md`. FORCE additionally carries the mandatory reminder to reload current rules, reconcile inherited blockers, find solutions and propose what is missing. Execute the next eligible action in the same invocation; the reminder is not a substitute for execution or a promise of background work. If a real restriction or normal Auto design choice blocks an action, name that action truthfully. Follow `PHDK_AUTO_CONTINUITY.md` for terminal status.

Do not narrate every command/file operation. Communicate lifecycle movement and material evidence.

At any user status question such as "¿qué estás haciendo?", "status", or "dónde vas", answer with the current lifecycle board/stage first, then relevant execution detail.

Send concise progress updates without turning ordinary transitions into approval questions or ending the task at a milestone. Ask the required normal Auto Design question at its actual decision point, not as a generic request to continue.

Both variants last for this goal in the active conversation. Exit on `PHDK salir de auto`, a clear owner stop, completion of the whole requested outcome, or the conversation ending. A status/link question, context compaction, or assistant-written checkpoint does not end an unfinished goal. Keep the factual mandate and task evidence across turns under `PHDK_AUTO_CONTINUITY.md`, but never save a reusable `auto=true` authority flag or resume from files alone in another conversation. This is an instruction to the assistant, not a daemon, scheduler, or shell executable.

## Full lifecycle, one authorization

Auto's identified goal authorizes its development and delivery lifecycle. It never authorizes UAT Prep, UAT or UAT Fix; a generic full-lifecycle goal does not replace the explicit UAT command.

### Mandatory intent-to-implementation reconciliation

On every explicit Auto invocation, reread the complete current intent and requirements baseline, including confirmed commitments, non-goals and acceptance criteria, and compare it with actual product source and current evidence. Review the whole baseline even when existing Capture/Plan artifacts look complete. Reuse them only after verifying freshness, coverage and consistency with the current request; record the reconciliation in `IMPLEMENTATION_PLAN.md` and `PHDK_COMMITMENT_COVERAGE.md`. Reviewing from the beginning does not mean recreating valid documents or rewriting working code. A narrower current goal still limits what may be implemented; record unrelated gaps without activating them.

Classify implementation from inspected product behavior and source, not from the existence of a repository, README, package manifest, PHDK installation or old stage folders:

| Observed state | Required action inside Auto |
|---|---|
| Readable repository with no meaningful product implementation, including requirements-only or scaffold-only projects | Treat required product development as greenfield: finish/reuse architecture and applicable Design, then create and implement the complete authorized product. |
| Partially implemented product | Preserve valid code and complete every missing or incomplete in-scope requirement and its integration; resolve applicable new visual choices before dependent UI work. |
| Implementation appears complete | Reconcile every in-scope requirement with current source and validation evidence; repair gaps and reuse verified work. |
| Source cannot be read or the inventory is incomplete | Record UNVERIFIED/access evidence, diagnose the actual blocker and continue independent permitted work; never infer an empty or complete project. |

For each confirmed in-scope requirement, record existing source/evidence, missing behavior, implementation task/owner, and permitted development-verification evidence or its precise pending blocker. Record user stories/acceptance criteria as documentation and `UAT NOT RUN` separately; deferred acceptance is not a development blocker. Missing code for an already confirmed requirement is authorized implementation work, not a new feature requiring another scope approval. Explicitly documentary or planning-only requests keep their stated deliverable.

**Plan completion leads to applicable Design and then implementation in the same active goal.** Normal Auto obtains the unresolved visual choice; FORCE selects and continues. Once the applicable Design gate is satisfied, execute dependency-ordered workstreams without another development command, creating the required application structure, domain logic, data/persistence, APIs, UI, permissions, integration wiring and test source only where the intent calls for them. Keep developing until the entire authorized scope is implemented and integrated; then continue through applicable non-UAT Check/remediation and delivery; offer explicit `PHDK uat` afterward. A foundation, first feature or MVP does not replace a requested complete product. Missing external access or a design choice may block dependent operations, but does not excuse stopping all independent authorized development at a plan.

Do not mark required implementation, Integration or acceptance NOT APPLICABLE because the application has not been built yet. Plans, TODOs, placeholder tabs, disabled actions and fixture-only behavior do not establish implementation or acceptance. Update development coverage with concrete source and executed permitted non-UAT validation before marking implementation commitments verified; unresolved required product behavior remains unfinished. Acceptance stays `DEFERRED — OWNER OPT-IN`, not NOT APPLICABLE or a prerequisite for development completion.

### 1. Capture

After the full baseline reconciliation above, run Capture semantics if the professional requirements baseline is missing/incoherent. Ask only genuinely material missing requirements questions. If the baseline is already coherent and current, reuse it without restarting the interview merely because product code is absent.

### 2. Plan

Run `PHDK plan` semantics against the captured requirements. For greenfield, define the target solution/repository/UX architecture and implementation plan. For brownfield, reconstruct current architecture first, preserve valid decisions, define target state, and create an incremental convergence plan.

Ask only for architecture decisions that materially change product/security/infrastructure scope and cannot be resolved from standards/current decisions.

After Plan's exit gate passes, immediately run/reuse the applicable Design stage below, or record its evidence-based N/A and start the next eligible implementation task. Do not end with a plan, ask whether to start coding, or require a separate Developer Mode/PMO command for already-authorized development.

### 2.5. Design — lifecycle stage 25

Follow `PHDK_DESIGN.md`. Use the selected tech stack and content architecture to compare visual identity, composition, graphic system and in-context experience. Show references and actual representative previews where supported; finalize the existing style guide and decisions with retained repository assets, centralized tokens/component mappings and plan/task links. Keep a compact `25-design/HANDOFF.md` with actual decision provenance and visual evidence limitations.

**Auto asks; Auto Force decides.** Auto shows the complete coded decision map, coherent recommended bundle and composite preview; approve-all resolves it once, while selective overrides refresh the affected preview for final acceptance before dependent UI implementation. FORCE chooses a justified direction, records `AGENT_SELECTED_AUTO_FORCE` and continues immediately; it never waits for a PHDK design sign-off or labels its selection owner-approved. Preserve valid prior owner choices and actual owner restrictions. Reconcile only material changed decisions, not a repeated full interview. Missing visual tooling follows the disclosed specification-only policy, not a fake preview or an invented paid workaround.

### 3. PMO and workstream execution

Use PMO semantics to derive workstreams from the authorized goal, `IMPLEMENTATION_PLAN.md`, requirements, architecture ownership boundaries, applicable selected Design baseline, and current repo state. When Auto was invoked without a narrower textual goal and the project evidence identifies several parallel fronts, treat the Auto command as authorization to discover and present the candidate portfolio, not as authorization to silently select only one front.

When the workstreams are unambiguously contained inside an already explicit Auto goal, do not ask the owner to reconfirm the same portfolio.

Actually execute those workstreams. For a single straightforward stream, the current assistant implements it directly; the absence of parallel workers or PMO overhead never makes implementation optional. A PMO coordination document or worker assignment is not a completed workstream. A dependent UI workstream must consume the selected design baseline rather than independently inventing a different style.

When Auto was invoked generically and no single delivery goal exists, but multiple credible active fronts can be reconstructed, present the detected portfolio and ask the PMO confirmation question once. That portfolio confirmation becomes the Auto goal for the current conversation.

Do not ask "¿qué resultado concreto debe completar Auto?" merely because there is no single next TASK item when project-level evidence already supplies a coherent set of parallel fronts.

Ask for a missing goal only when neither a single goal nor a coherent candidate portfolio can be established from current project evidence.

When runtime-supported workers are available, the PMO orchestrator may delegate confirmed/in-scope workstreams under `PHDK_PMO.md`. Workers use **Auto execution semantics** inside one workstream but do not activate a nested `PHDK auto` lifecycle or recursively invoke Capture/Plan/Design/PMO.

### 4. Integration Review

Integrate and publish each completed value milestone as soon as its included workstreams and required technical evidence allow; after all milestone deliveries, perform the final PMO Integration Review for the whole goal. Reconcile shared files, APIs, schemas, data contracts, navigation, translations, version/changelog, and cross-workstream assumptions. Compare implemented components/tokens and layouts with the selected Design baseline at source level; preserve actual runtime fidelity verification for UAT.

### Mandatory debug-widget verification

For every applicable app-style product, Auto must inspect `DEBUG_DIAGNOSTICS_STANDARD.md` as a separate required source/static verification gate, alongside available skills and capability checks. Discover the *actual source implementation* and its usage sites: do not assume a version label or an old checklist establishes compliance. If absent, implement a single shared always-visible version → clipboard → trash icon-only component on public home, login, shell and admin, including unauthenticated visitors and debug OFF, compact fixed visual metrics (only `vX.Y.Z`, 12px text, 28×28px visible buttons, 14×14px icons, 4px gap; never SHA/date or oversized tiles), exact handlers, green checkmark success/revert, sanitized verbose report, cache reset and safe access gates. Add focused component/unit test source; runtime acceptance is deferred until explicit `PHDK uat` and follows `PHDK_PRODUCTION_VERIFICATION.md`. Trace evidence to source files, actual permitted results and the final Check report; mark unresolved items BLOCKED/FAIL rather than silently skipping. For projects to which the standard does not apply, record an evidence-backed NOT APPLICABLE. Do not misrepresent code review as browser/runtime verification.

### Optional explicit UAT only — never an Auto stage

Record lifecycle stages **45 — UAT Prep**, **50 — UAT** and **60 — UAT Fix** as `DEFERRED — OWNER OPT-IN`. Auto and Auto Force do not enter these stages, build or seed acceptance fixtures, provision synthetic identities, open browser journeys or run acceptance. Keep user stories, criteria and milestone-to-story mapping as documentation only. A missing Prep/UAT handoff or an old failed acceptance report does not block the next authorized development stage.

After development delivery, offer `PHDK uat` as an optional future command without waiting for an answer as a delivery gate. Only a fresh explicit invocation starts acceptance under `UAT_STANDARD.md` and its necessary Prep under `PHDK_UAT_PREP.md`. A standalone explicit `PHDK uat prep` prepares identities only and stops without launching UAT. `PHDK uat fix` requires its explicit invocation or authorization within an active explicitly initiated UAT. Production-only verification, real role sessions, browser readiness, safe run-owned fixtures and verified cleanup remain governed by the UAT standards; Auto grants none of these execution permissions.

### 7. SEO and AEO/GEO

After Integration Review (without running UAT), run `PHDK_SEO.md` on public indexable pages and then `PHDK_AEO_GEO.md` on applicable public answer/discovery content. Show separate status-board rows and transitions, preserve `65-seo/` and `67-aeo-geo/` handoffs, execute safe in-scope source fixes and rerun affected permitted non-UAT checks; update documented acceptance criteria without starting UAT. Mark either NOT APPLICABLE only with evidence when a product has no relevant public discovery goal. Neither stage silently authorizes browser, live probes, paid calls, production changes or fabricated AI visibility. Do not proceed to Check without verifying both gates/explicit N/A records. Reconcile resulting tasks with the commitment ledger.

### 8. Check and remediation

Run `PHDK check` against the integrated candidate. Under Auto, AUTO-FIXABLE and FIXABLE WITH VALIDATION gaps that are within the authorized goal are automatically approved for remediation; repair them, rerun applicable validation, and rerun Check. Verify applicable Design decision provenance, retained assets and source fidelity; report runtime fidelity as deferred acceptance. Check/remediation cannot trigger Prep/UAT/Fix or turn missing optional acceptance evidence into a development blocker. DECISION REQUIRED / EXTERNAL-MANUAL / out-of-scope findings remain explicit; FORCE must not manufacture a missing owner design approval as a blocker when its valid agent selection is recorded.

### 9. Delivery

Complete final repository verification, version reconciliation, normal branch/PR delivery, merge, and remote verification under `MAIN_DELIVERY_STANDARD.md`.

No separate ceremonial approval is required between these lifecycle stages inside the identified Auto goal. Normal Auto's unresolved visual decisions and preview approval are the explicit Design product-input exception; FORCE decides and continues. Real owner restrictions and actual controls remain binding in both.

## One complete goal, no ceremonial stage approvals

Take scope from the owner's current request and the strongest available project requirements baseline. When `PHDK capture` artifacts exist, use `PROJECT_INTENT.md`, `REQUIREMENTS_TRACEABILITY.md`, `PRD.md`, and `FEATURES.md` as the canonical project-level scope/intent inputs. The goal may include multiple features, packages, stages, or an explicitly selected backlog. Break it into implementation steps internally and continue through all of them; finishing a slice, scaffold, feature, stage, candidate version, or PR is not finishing the whole goal. Do not reduce an explicitly requested complete project to its first release or MVP.

The activation authorizes necessary in-scope planning, Design, implementation decisions, code/documentation/test-source changes, integration repairs, final verification, version metadata, commits, branch push, PR, and merge under `MAIN_DELIVERY_STANDARD.md`. Do not ask for an OK per plan, file, stage transition, feature, risk label, commit, or merge. This does not waive normal Auto's actual Design choices under `PHDK_DESIGN.md`. Honor an explicitly narrower audit/local/branch/PR-only outcome or a different delivery target.

Use existing product requirements, architecture, selected design baseline/tokens, and repository conventions to resolve routine implementation choices. Prefer a reversible choice consistent with them and record material assumptions. Do not restart a specification interview, handoff-approval cycle, or bootstrap approval merely because another PHDK template contains one. The guided Design session resolves only still-open visual decisions; routine fidelity corrections do not reopen it.

If there is no identifiable single current goal, inspect Capture/Plan/PMO artifacts, requirements, active branches/changes, UAT/Check findings, and current plans for a coherent active portfolio. If one exists, enter PMO portfolio confirmation rather than asking for a single goal. Only ask for a missing goal when no coherent single goal or portfolio can be derived. Do not select an arbitrary stale TASK item or unrelated backlog entry.

Current authorization covers the sensitive behavior actually described in the goal; authentication, data, payments, infrastructure, and policy labels do not create a second PHDK-only human-review gate. Review the actual behavior carefully. A broad statement that there is no risk does not prove that fact or authorize undisclosed destructive behavior, unrelated access, new spending, or a new material product/security decision. Use a safe in-scope alternative where possible. Isolate a genuinely unresolved decision and continue independent authorized work before asking only for that missing decision.

## Keep development moving

1. Read the current request, active repository instructions, actual worktree, target, toolchain, hooks, and requirements. Define the completion criteria for the whole goal and identify final verification commands and access prerequisites early. Use the reconciliation rules in `PHDK_UNLOCK.md` to correct actual stale documentary stops contradicting this authorization; no extra unlock command is required. This does not silently start a full standards upgrade unrelated to the goal.
2. Use a suitable existing task branch or create one from a known target. Preserve unrelated edits and other contributors' work. Keep one coherent candidate **per value milestone**, publishing each safely before widening to the next while retaining the whole goal's unresolved commitments. Do not create a release, push to `main`, or require acceptance merely because a lifecycle stage ended. Completed value milestones use the publication rule below.
3. Complete/reuse the applicable Design baseline, then implement the complete agreed behavior and necessary tests, documentation, states, permissions, and integration wiring. A TODO, disabled path, scaffold, fabricated data, or claimed future stage does not satisfy a requested working feature. Do not silently shrink the goal to report completion.
4. Maintain concise factual task/progress records. Complete the next necessary eligible step within the same goal without requesting permission to continue. Record normal Auto's unanswered Design input precisely and do not implement the dependent UI until resolved; FORCE makes the visual choice and continues. New issues may be repaired when they prevent the requested behavior or its verification; unrelated enhancements remain outside scope.
5. When a component is blocked, make bounded in-scope repairs, use an already permitted route, or continue independent parts. Apply `PHDK_AUTO_CONTINUITY.md`: pending assistant work and stale state are not external blockers; in FORCE, PHDK-only reviews/design waits are nonblocking without investigation. After an actual rejection, report, diagnose, repair, revalidate and retry the affected authorized delivery operation; continue while permitted progress remains. A dependency, current owner restriction or actual control may block one operation without blocking all development. Do not repeat an unchanged failing command or wait in a polling loop. Only when no permitted progress remains may a terminal report identify the exact affected operation, observed reason, unfinished work and precise resumption action, or ask the one required normal Auto Design question, instead of asking for a generic OK.

## Verify the whole candidate at the end

Complete the *active milestone's* required development and permitted checks before publication; do not wait for unrelated later milestones. Write necessary test-source coverage with the implementation; do not execute runtime acceptance in Auto. Only a separately explicit `PHDK uat` may run acceptance against the permitted versioned deployed candidate under `PHDK_PRODUCTION_VERIFICATION.md`. Local operations remain source review, formatting, lint, static typechecking, safe compilation/builds and static security analysis. No local unit/in-process/mock/runtime tests, application servers, Docker, new staging or databases. A required existing hook that demands prohibited execution must enter the [hook decision procedure](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) before a publication blocker or question is issued; never bypass the hook or run the prohibited step.

Do not run full install/build/test cycles after each stage. Preserve actual mandatory controls at the operation they govern: deferring optional acceptance never permits skipping a hook or claiming unperformed verification. Avoid unnecessary checkpoint commits that create early validation cycles; any necessary checkpoint still obeys repository rules and is not a release. The pre-implementation Design decision is not runtime QA and does not defer visual direction until UAT.

Both Auto and FORCE authorize the permitted synchronous static/build plus inspected hermetic unit/contract checks needed to deliver this goal without asking for repeated consent. Inspect actual scripts for scope and side effects. A command called build or lint is not safe if it starts an application, runtime test, database, container or live service. Preserve actual owner restrictions and the production-first boundary, isolate concrete conflicts, and never bypass a hook.

When a build, packaging check or Git hook has ambiguous effects or conflicts with local verification policy, load and apply the [decision procedure](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) **before executing the command, declaring BLOCKED, or requesting user input**. Inspect the actual command chain and provenance; run permitted static steps and repair only proven PHDK-managed or legacy PHDK-generated steps within the authorized task. Preserve independent owner/external/unknown controls and prepare a concrete gate-change proposal if authorization is missing. Never request a prohibited local-runtime exception or initiate UAT to satisfy the gate.

After every in-scope part is implemented and integrated, complete the permitted static checks and versioned delivery needed for the existing production autodeploy, verify the deployed revision with available non-UAT evidence and report any unverified deployment honestly. Do not run UAT Prep/UAT/Fix; offer optional `PHDK uat` only after delivery and report `UAT NOT RUN`. Review the entire outgoing diff and final evidence for the whole goal. Documentation-only goals use complete source/reference and policy-scenario review where relevant; do not invent an application build or runtime UAT for a standards repository.

Fix in-scope development and Check failures; do not reopen historical UAT FAIL cases or rerun acceptance without explicit `PHDK uat` authorization; rerun affected permitted non-UAT checks until the candidate meets completion criteria or a concrete unsatisfied control/access/decision blocks it. Expand verification only to address remaining risk or a required gate. Do not delete meaningful failing tests, weaken a check, label a failure passed, or declare all tests passed when any required check did not run. The assistant performs permitted checks; do not hand routine source verification to the owner.

Necessary mechanical formatting repairs for an applicable failing gate are part of this goal, including an existing workflow file when its meaning is demonstrably unchanged. Review the exact diff and use appropriate parsed/source evidence to retain commands, triggers, jobs, permissions, and other behavior. Do not demand another OK solely for a non-semantic format repair. This narrow permission does not authorize workflow behavior changes, CI execution, unrelated cleanup, or removing the gate. If equivalence or scope cannot be established, isolate that blocker and finish independent work.

The final development-verification boundary covers the authorized goal. Behavioral acceptance remains deferred until a fresh explicit `PHDK uat`. Browser/headless work is confined to separately authorized UAT/UAT Fix on the permitted deployed target; no unrelated application probes, real-data mutations, paid verification or provider writes. Requested bounded provider metadata/log reads are separate diagnostic evidence. Do not require human testing after every stage or invent a human-acceptance prerequisite for an otherwise permitted merge. Normal Auto's earlier Design input remains distinct from final runtime acceptance.

## Deliver once the complete candidate is verified

Reconcile the final version and changelog against fresh remote `main` using the repository standard. Apply the milestone publication model below, never a version merely for each internal stage. Ensure source-changing commit subjects start with the resulting version; if integration changes version metadata or behavior, refresh affected permitted checks. Follow existing commit rules without unnecessary checkpoint releases.

Finish the scoped branch push, PR, actual required controls, merge, and remote content/version verification. Current owner approval is already present for the identified delivery outcome; no additional PHDK-only human sign-off is required at the end. FORCE treats PHDK-only human/manual/formal reviews as nonblocking without investigating them and proceeds with technical diff review, mandatory permitted checks and delivery. Honor already-known actual controls and use real rejection evidence for the report/diagnose/repair/revalidate/retry cycle above; do not turn it into a preventive FORCE review/protection lookup or stop at the first rejection. Finish permitted repairs and independent work before reporting an operation genuinely prevented by a current owner restriction or actual control. Never use an admin override, force-push, skipped hook, alternate credential, or fabricated review to evade it.

A permitted update to `main` may trigger the existing GitHub-connected autodeploy. Do not disable it, create Actions/workflows, deploy through Railway/provider CLI/API/dashboard, or change provider/repository settings. Report code integration and observed deployment state separately; neither a static check nor a merge proves production health.

## Relationship to PMO

Auto is the end-to-end lifecycle orchestrator for one authorized project goal. PMO is the multi-workstream coordination stage inside that lifecycle and remains independently invocable with `PHDK PMO`.

A PMO worker does **not** recursively activate Auto as a command. It uses Auto's bounded execution semantics only for its assigned workstream.

When a PMO worker uses Auto execution semantics:
- its scope is exactly one confirmed/in-scope workstream contract;
- PMO supplies the intent/requirement links, ownership boundaries, dependencies, branch/worktree and the relevant selected Design baseline slice;
- the worker completes that workstream without per-stage approval, but does not run Capture/Plan/Design/PMO/UAT/Check lifecycle stages independently;
- Auto returns changed files/commits/checks/assumptions/blockers to PMO;
- PMO, not the worker, owns shared/global version/changelog/schema/navigation/design-system integration and the combined candidate;
- the worker does not select another workstream, silently replace the selected visual direction or delegate further.

A standalone explicit Auto invocation owns the complete lifecycle described above.

## Entry from `PHDK upgrade force`

A completed `PHDK upgrade force` **offers**, but never directly initiates, this mode. Require the fresh affirmative response to the exact post-upgrade Yes/No question in `PHDK_UPGRADE.md` before entering AUTO FORCE; a "Sí" to that question is enough, so do not require a second command. A no or no answer leaves Auto inactive. Before opening another branch/worktree, finish or truthfully block the forced standards upgrade's own remote-main publication checkpoint in `PHDK_UPGRADE.md`, including already-published no-op verification. Synchronize clean local main and close the completed owned branch/worktree when applicable; reuse any same-goal unfinished branch/PR. Reuse the upgrade phase's fresh Stack Security Review as the Auto baseline when its inputs/advisories remain current.

If an unfinished authorized goal is already identified, continue it. Otherwise the inherited goal is bounded repository maintenance: reconcile current code/configuration with current PHDK and recorded product intent, remediate compatible in-repository security/standards gaps, complete applicable Check/remediation and normal delivery, and **do not invent new features**. Existing multiple fronts use normal PMO portfolio handling.

This owner-confirmed entry preserves all Auto Force boundaries: no UAT without explicit `PHDK uat`, no major migration or material new product/security decision without required owner input, no provider administration/new infrastructure/spending/secrets authority, no bypass of actual hooks/access/security controls, and no background continuation.

## Relationship to other PHDK commands

- Auto and `PHDK auto force` use the normal branch/PR delivery route. Either explicit invocation for the identified goal replaces Developer Mode for that goal, including a currently identified task whose direct push stopped. Satisfy the actual failed control before the permitted normal delivery; this is a new owner instruction, not a retry/bypass of the stopped direct push. FORCE adds no investigation of PHDK-only reviews. A later explicit Developer Mode activation replaces Auto for its eligible requested task; neither mode silently inherits the other's permissions.
- `PHDK design` authors the pre-implementation design package; Auto includes it as stage 25 and follows its mode-specific decision policy. `PHDK designer mode` remains a separate interface-improvement implementation mode, not an automatic replacement for the Design stage.
- Unlock repairs documentary blockers; Auto also carries the whole authorized development goal through final verification and delivery. A scoped rule repair does not start unrelated product work or cancel the rest of the current Auto goal.
- A bare `PHDK upgrade` keeps its standards-sync plus read-only [Stack Security Review](PHDK_SECURE.md#stack-security-review) contract. **`PHDK upgrade force` finishes and offers optional Auto Force:** after successful, verified synchronization/publication, it asks for an explicit Yes/No decision. Only an affirmative answer enters this mode (without another typed command). Auto/Force authorizes compatible in-repository security maintenance discovered by the mandatory review, including supported same-major runtime security patches and compatible dependency fixes, followed by normal versioning/delivery. It does not authorize major migrations, provider administration, new infrastructure, spending, secrets/account operations or changes excluded by the owner.
- Auto changes PHDK's development cadence and eliminates ceremonial PHDK-only approval pauses for the current goal, with normal Auto's explicit Design-choice exception. Its specific cadence takes precedence over generic per-slice verification, interview, stop-and-ask, or handoff templates. Standalone Auto may delegate bounded in-session tasks under `PHDK_INTELLIGENT_EXECUTION.md`; PMO workers themselves cannot delegate. Auto never grants unattended/background/post-conversation execution, recurring work, expanded credentials, or removal of actual security/access/repository controls.

## Completion report

The final report must close the lifecycle explicitly. Include a compact final board showing the terminal status of every applicable stage, links/paths to principal canonical artifacts, and the historical run folder. Verify the run-level historical `LIFECYCLE.md` is complete before claiming lifecycle completion.

After reporting the actual publication/verification result, include the learning closeout from `PHDK_RETROSPECTIVE_STANDARD.md`: retrospective path/status, a concise evidence-based summary of what PHDK should improve, and which findings remain local or already supported. Separate proposed canonical changes from implemented changes; no automatic submission or framework modification follows. Include applicable critical-change acceptance/cutover dispositions independently of development completion. A missing retrospective artifact is reported truthfully, not used to revoke completed source delivery.

Example:

```text
PHDK Auto — final lifecycle
Preflight ............ COMPLETED
Capture .............. REUSED
Plan ................. COMPLETED
Design ............... COMPLETED / REUSED / NOT APPLICABLE
PMO / Workstreams .... COMPLETED
Integration Review ... COMPLETED
UAT Prep ............. DEFERRED — OWNER OPT-IN
UAT .................. DEFERRED — OWNER OPT-IN
UAT Fix .............. DEFERRED — OWNER OPT-IN
SEO .................. COMPLETED / NOT APPLICABLE
AEO/GEO .............. COMPLETED / NOT APPLICABLE
Check ................ COMPLETED — ALIGNED
Remediation .......... NOT APPLICABLE
Delivery ............. COMPLETED

Development: DEVELOPMENT COMPLETE
Acceptance: UAT NOT RUN
```

Report `DEVELOPMENT COMPLETE`, `PARTIALLY DELIVERED` or `BLOCKED` from actual development/delivery evidence, separately from `UAT NOT RUN`. Deferred UAT never means ACCEPTED, FAILED or a development blocker. Report once the entire authorized development outcome and permitted delivery are complete: implemented scope, final verification and repairs, version/commit/PR/remote target, selected Design decision provenance where applicable, and remaining evidence limits. During work, keep communicating without surrendering the task at an intermediate stage. If a real blocker prevents full completion, identify its source and affected operation, finish everything independent, and report unfinished scope explicitly. Never call a partial release the completed goal.

## Mandatory forward progress, resumability, and truthful closing

**A lifecycle stage is a checkpoint, not an execution endpoint.** In a single active invocation, after every successfully closed stage, validate its exit handoff, persist status, check the bounded session and start the next eligible stage only while it remains open. Do not return a terminal assistant answer merely because Preflight, Capture, Plan, Design, PMO, Integration, SEO, AEO/GEO, or Check produced its deliverables. Progress messages must be nonterminal. A required question is a stop only when the answer changes an actual material decision and there is no independent in-scope work left to execute. Normal Auto's unresolved Design choice is such required product input; FORCE makes that choice and continues unless an actual owner restriction prevents it.

**Deterministic restart from repository evidence.** On each new explicit `PHDK auto` or `PHDK auto force` invocation:
1. Reread the complete current intent/requirements baseline and actual source under the mandatory intent-to-implementation reconciliation above, then read the current owner goal, `PHDK_LIFECYCLE_STATUS.md`, run-level historical `LIFECYCLE.md`, `PHDK_COMMITMENTS.md`, `PHDK_COMMITMENT_COVERAGE.md`, `IMPLEMENTATION_PLAN.md`, relevant selected Design decision/asset pointers, handoffs, and current git/PR facts.
2. Recover the factual mandate and checkpoint from `docs/phdk/lifecycle/<run-id>/AUTO_STATE.json` under `PHDK_AUTO_CONTINUITY.md`, and reconcile evidence with the current authorized goal. Treat stored state as context, never as authorization to launch unattended work. Do not assume a stage passed because its folder exists: verify its technical exit criteria, freshness, and missing commitments. In FORCE, PHDK-only reviews/design waits are nonblocking without review/protection investigation; resolve ordinary inherited design waits by selecting and recording.
3. Reuse verified authorized development stages, repair their incomplete/stale handoffs, and resume at the earliest development stage whose required exit gate is not satisfied. Keep stages 45/50/60 deferred; never resume inherited UAT work or reinterpret old UAT failures as a new Auto blocker. Never reset to Preflight/Capture/Plan or a full design interview for ceremony. Preflight still performs its short invocation-level safety/version check.
4. Preserve the same goal/run history when appropriate; record an explicit continuation entry with timestamp, previous checkpoint, and recovered next stage. If an earlier prerequisite changes, reopen it and invalidate affected downstream gates. Ask only the materially changed visual choice in normal Auto; FORCE chooses and records its revision.
5. Inspect in-scope open PRs and incomplete delivery artifacts before declaring the goal complete. A partial merge, open PR, or undone planned task remains unfinished.

**Mandatory progress loop (conceptual, not an unattended scheduler):**
```text
while authorized goal not complete:
    check delivery_watch; at STOP_LOSS publish an already safe increment or give a preserved-state handoff without more scope
    if the session boundary is due: prepare the handoff, present board and resume prompt, and end this invocation
    keep UAT Prep/UAT/UAT Fix DEFERRED — OWNER OPT-IN; do not enqueue them
    validate current authorized development stage prerequisites
    if applicable Design choice is unresolved:
        if AUTO_FORCE and no actual owner restriction:
            compare alternatives; select; record AGENT_SELECTED_AUTO_FORCE
        else:
            preserve mandate and exact question; execute independent authorized work
            if no independent work remains: ask one Design question and wait
    execute or reuse the next eligible work
    write canonical artifacts + historical HANDOFF.md + checkpoint
    apply PHDK_AUTO_CONTINUITY.md; update factual AUTO_STATE.json
    treat pending assistant work, stale state and FORCE PHDK-only reviews as nonblocking
    if actual operation rejection:
        report briefly, diagnose actual cause, repair within scope, revalidate
        retry authorized delivery when repair or new evidence changes the result
        verify remote main after success; keep going while permitted progress remains
    if unresolved actual control, current owner restriction or material dependency:
        execute independent authorized work
        if no permitted progress remains: report precise BLOCKED evidence and resumption action
    else:
        recheck the session boundary before advancing to the next eligible stage
verify all commitments + in-scope PRs + final delivery gates
report actual delivery, then bounded retrospective findings/status
only then report COMPLETED when the delivery gates actually passed
```
Except for the documented session boundary, no generic response-length, task-count, stage-count, or conversational milestone limit authorizes stopping at a successful stage. Respect real host/tool execution limits: when work cannot continue in this invocation, checkpoint accurately and say `INTERRUPTED — NOT COMPLETE`, without pretending to schedule a background continuation.

**Every exit response must include actionable next-step guidance**, even when the task is interrupted:
```text
PHDK Auto — <COMPLETED | BLOCKED | SESSION_HANDOFF | INTERRUPTED — NOT COMPLETE>
Goal: <goal>
Last verified stage: <stage>
Next pending stage: <stage / NONE>
Unfinished commitments: <IDs or NONE>
In-scope open PRs: <numbers or NONE>
Why execution stopped: <completed delivery / exact blocker / DESIGN_AWAITING_OWNER / session budget or context boundary / host execution boundary>
Next action: <automatic continuation in this invocation, exact owner answer/action,
or "Run PHDK auto again to resume from <stage>" only when a new invocation is required>
Checkpoint: PHDK_LIFECYCLE_STATUS.md
History: docs/phdk/lifecycle/<run-id>/
```
Use `COMPLETED` only after final completion audit, required checks, all scoped PR integration, and verified delivery. `INTERRUPTED` must never be presented as success or as an automatic background task. When no owner action is required, do not tell the user to rerun at each stage; continue now. A normal Auto Design answer resumes the same active goal without rerunning the command. When the active session is genuinely over, the next invocation recovers persisted evidence rather than demanding repeated stage commands.

## Mandatory terminal delivery gate

### One-time historical Git hygiene on adoption

On the first PHDK auto/auto force run in a **local** checkout after adoption, inspect `.git/phdk/git-hygiene-state.json` and perform the bounded **local-only** historical inventory in `PHDK_GIT_WORKSPACE_CLOSEOUT.md`. Independently verify merged PR, head/merge SHA and open-PR evidence before retiring clean eligible local branches/worktrees with `scripts/phdk_git_history_cleanup.py`. Preserve remote GitHub branches regardless of merge state. Retain unresolved **local** findings. This foreground local hygiene is no new milestone, release or authorization to delete remote refs, and is not triggered by bare Upgrade. Without local filesystem or PR proof, report NOT_APPLICABLE/RETAINED and continue independent authorized implementation.

### Milestone publication loop and optional later UAT

Plan's `MILESTONE_PLAN.md` is executable delivery structure. During PMO/workstream execution, Auto completes milestones in dependency order. A milestone is not a lifecycle stage or an internal agile slice and must not be created merely to force a commit; Design exit by itself is not a publication boundary. Internal slices can be incomplete or non-usable on their own, but the milestone must deliver the declared coherent user capability or complete enabling capability before publication.

When a milestone's included workstreams/slices are integrated and its declared permitted technical evidence is satisfied, apply `PHDK_PROJECT_MANAGEMENT_STANDARD.md`, `PHDK_PRODUCTION_VERIFICATION.md` and `MAIN_DELIVERY_STANDARD.md` to publish that milestone: refresh `main`, reconcile the actual SemVer increment, update version/changelog metadata, create version-prefixed commit(s), push the scoped branch, open/update the PR, satisfy applicable controls, merge to `main`, and independently read back the new main SHA/version. Record what is **IMPLEMENTED**, **PUBLISHED**, **DEPLOYED**, **ACCEPTED**, simulated/mocked and `NOT RUN` separately; a screen/mock or static check never upgrades those states. After the verified remote merge, execute PHDK_GIT_WORKSPACE_CLOSEOUT.md from the appropriate local Git worktree: fetch and fast-forward local `main`, verify it exactly matches fresh `origin/main`, retire only proven-integrated milestone branches/worktrees with clean ownership evidence, and record LOCAL_MAIN/LOCAL_CLEANUP. Do not push local main again or delete dirty/unmerged work. If the executor only has GitHub API access and no local checkout, record NOT_APPLICABLE_REMOTE_ONLY without pretending the owner's computer was synchronized. Resolve local drift before creating the next local milestone branch; then continue without a PHDK-only approval reminder. Static verification is not runtime acceptance.

Do **not** run the complete UAT/Check lifecycle or stop for acceptance after each milestone. After all planned milestones are implemented and delivered, run the final cross-milestone Integration Review and non-UAT Check, complete delivery, then offer optional explicit `PHDK uat`. UAT consumes the milestone plan and creates milestone-to-user-story acceptance coverage. If later UAT/Fix/Check remediation changes source, that change receives its own normal versioned delivery; no version-only final bump is created when the last milestone already represents the final source state.

After each successfully verified milestone PR merge, perform safe **local-only** main/worktree/branch closeout in `PHDK_GIT_WORKSPACE_CLOSEOUT.md`. Report the GitHub remote branch as `RETAINED_BY_POLICY` (or `ALREADY_ABSENT`) without deleting it. Remote retention is never an Auto/Force completion gate; only a separate specific owner request naming a branch may authorize remote deletion. Never modify GitHub settings, force-update refs or confuse local cleanup with source publication. At delivery enforce the five proofs in `MAIN_DELIVERY_STANDARD.md`; retain verified source, version, PR, merge and remote-main evidence without redundant main push. UAT remains opt-in.

## Initial debug-widget implementation gate

**Immediately after Preflight and before treating Capture/Plan artifacts as reusable**, read `DEBUG_WIDGET_READINESS.md` for the current candidate and verify every applicable surface against `DEBUG_DIAGNOSTICS_STANDARD.md`. Missing or stale evidence must be repaired by inspection, not silently marked passed. Put functional failures into the authorized workstream implementation plan: wrong placement, visible commit/date, oversized buttons, absent diagnostic event collection, fake clipboard/checkmark, fake cache clear, missing logout/cookie invalidation, missing tests. Implement these defects and run permitted static checks within the authorized development goal; retain deployed acceptance as `UAT NOT RUN` until a separate explicit UAT invocation; recheck them after integration because later UI work can regress shared mounts. Preserve safe authorization/redaction and avoid browser-wide cache claims. If a defect is out of scope of the specifically authorized goal, report it explicitly as an unresolved gate; never call the app fully PHDK-compliant.

## Production-first verification override (v2.58.0)

**Mandatory:** Apply [PHDK_PRODUCTION_VERIFICATION.md](PHDK_PRODUCTION_VERIFICATION.md). Owner-authorized production-only UAT remains required for live acceptance; the hermetic local code-test exception does not authorize product/provider probes, staging-only identity, or blanket production-test prohibitions. Local operations are limited to static analysis, lint, typecheck and safe builds; Docker, local runtime tests and separate staging/databases are prohibited. UAT must use existing versioned production deployment and existing database, strictly scoped run-owned synthetic identities/records, audit, automated cleanup and verified revocation on success, failure and interruption. Never touch real data or bypass existing security hooks; apply the [hook decision procedure](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) before reporting an unresolved verification gate BLOCKED. The Design stage does not create a preview-server, browser or local-test exception.


## Hook compatibility (v2.61.0)

Apply the [hook decision procedure](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) before executing an ambiguous build/packaging/hook command, declaring its conflict BLOCKED, or asking the owner. Inspect the command chain and provenance, automatically repair only proven PHDK-owned incompatibilities within authorized remediation, and preserve independent security/version/branch/commit gates. Owner-owned, external and unknown controls retain their authorization boundary; prepare a concrete proposal for any unresolved gate. Never request a prohibited local-runtime exception, execute excluded tests, use --no-verify or start UAT to satisfy a hook.
