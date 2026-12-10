## Cumulative scope and owner choices (v5.1.0)

Keep original and added commitments until DONE or explicit owner removal with traceable evidence. A later approval is not an implicit replacement of the earlier mandate; reconcile the pinned baseline, milestones and final cumulative IDs. Follow [Auto continuity](PHDK_AUTO_CONTINUITY.md#cumulative-mandate-and-standard-application-choices-v510), [completion proof](PHDK_COMPLETION_GATE.md#cumulative-auto-completion-proof-v510) and [Secure choices](PHDK_SECURE.md#nonautomatic-standard-application-decisions-v510).

## Security coverage and truthful closure (v5.0.0)

Link security obligations to the confirmed baseline, category coverage and cryptographic boundary IDs. An assessment-only obligation may finish with a concrete outside-scope recommendation; an authorized implementation cannot be silently recategorized to finish it. Follow [Secure coverage](PHDK_SECURE.md#evidence-bounded-security-completion-v500) and [completion evidence v2](PHDK_COMPLETION_GATE.md#security-coverage-contract-v2).

## ULEDS request authorization boundary (v4.2.1)

Sources from `PHDK_ULEDS_STANDARD.md` (client/backend/deploy, support, contextual comments) and the `PHDK_DEVELOPMENT_LEDGER_STANDARD.md` may identify *candidate* defects or improvements, but an anonymous user/support conversation cannot approve new product scope. `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md` controls safe intake and `PHDK_HEAL_STANDARD.md` outputs prioritized proposals; only explicit owner confirmation places a selected item inside PHDK's active commitments and Plan/PMO/Auto. Unapproved incidents remain visible for triage, not authorized development, deployments, provider work or background processes.

# PHDK Commitment Ledger and Completion Gate

## Authority and applicability

This standard governs Capture, Plan, PMO, Auto, Integration, UAT, SEO, AEO/GEO and Delivery for every PHDK lifecycle. It is a governance and evidence contract, **not** authorization to work beyond the owner-confirmed scope, bypass review, run agents in the background, or perform provider writes. All work remains in-session under `EXECUTION_SCOPE.md`.

## Canonical record: PHDK_COMMITMENTS.md

Capture creates and maintains `PHDK_COMMITMENTS.md` as the single durable inventory of proposed, confirmed, completed, blocked and explicitly excluded commitments. A stable ID (`CMT-001`, etc.) is never reused or silently deleted. Each row must include:

| Field | Requirement |
|---|---|
| ID / title | Stable identity and testable outcome |
| Origin | Owner statement, Capture, PRD, existing plan, defect, UAT, PR or inferred discovery; link evidence |
| Category / priority | Feature, defect, technical, security or operational; P0/P1/P2 |
| Scope decision | PROPOSED, CONFIRMED, DEFERRED or CANCELLED, with dated owner decision/evidence for latter two |
| Acceptance criteria | Observable conditions, linked requirement/story and case IDs |
| Plan / workstream | Task ID, WS ID, dependency and owner |
| Execution status | NOT STARTED, IN PROGRESS, BLOCKED or IMPLEMENTED; distinguish implementation from delivery |
| Verification | Permitted source/static evidence and actual outcomes; UAT NOT RUN / DEFERRED — OWNER OPT-IN in Auto, separate from explicit UAT case results |
| Git delivery | Branch, commit(s), PR URL/number, PR state, merge SHA and verified target branch |
| Final disposition | DONE, BLOCKED, DEFERRED or CANCELLED, with reason and next owner action if unresolved |
| Last update | Revision/time of the last verified change |

Never calculate progress from narrative optimism. Report percentages only when a weighted/denominator methodology is specified; default to `verified DONE confirmed commitments / all confirmed non-cancelled commitments` and separately show blocked/deferred, so a deferral does not inflate completion. Show counts and denominator. An implemented-but-unmerged change is **not DONE** when delivery to the target branch is in scope.

## Capture inventory confirmation

Before closing Capture, discover requirements from owner input, prior plans, code, known defects, unfinished tasks, UAT, open PRs and current repo evidence. Present the proposed inventory in a legible summary with stable IDs and explicit exclusions; ask one scope-completion question: “These are the items found. Are they all, or do you want to add defects, features or other commitments?” Accept additions and iterate **only when the owner adds something material**. When the owner explicitly already confirmed the scope in the current conversation, reuse that confirmation without another ritual question. If the owner cannot answer, mark unknowns and do not treat silence as confirmation for a material scope choice. Capture delivers a reconciled ledger, baseline traceability, and a concise end-of-stage accounting: included, excluded/deferred, uncertain, and what Plan must consume.

## Plan accounting

Plan maps every CONFIRMED commitment within the current authorized goal to at least one actionable task/workstream and acceptance criteria. Produce `PHDK_COMMITMENT_COVERAGE.md` retaining every ledger ID and its relationship to this run, with architecture decision, task, workstream, dependency, acceptance case and gap for in-scope items. Keep other confirmed commitments visible as outside this run's scope without executing, cancelling or silently deferring them. Execution gates, active ownership and run-completion denominators apply to the current authorized goal; a whole-project goal includes all its confirmed requirements. Fail the Plan exit gate when a confirmed in-scope commitment lacks execution ownership or an explicit blocker. Do not quietly drop an in-scope item because it is inconvenient or already partly implemented.

Record the inspected implementation state, source/evidence and exact missing behavior for each confirmed in-scope requirement. Plan completion establishes execution readiness, not IMPLEMENTED or DONE status. Inside Auto, immediately execute the plan and update those rows as actual implementation and validation evidence become available.

## PMO portfolio confirmation and visibility

Before activating workstreams, PMO shows the complete detected portfolio AND asks: “Is this the complete portfolio, or should I add other features, failures or priorities?” Accept additions and update ledger, Plan coverage, owners, dependencies and workstreams before execution. Skip repeat questioning when the portfolio is already confirmed or its workstreams are unambiguously contained in the explicit current Auto goal. Decomposing that goal does not add new scope; genuinely new commitments outside it do not become active from inference alone.

Maintain `PMO_STATUS.md` as a current control-center dashboard plus `PMO_PROGRESS_REPORT.md` as a dated append-only milestone/decision journal. Show overall confirmed/done/active/blocked/deferred counts, computed completion fraction, then per workstream: objective, accountable owner/worker, status, verified done/total commitments, evidence and last milestone, current activity, next action, blockers/dependencies, PR state and owner decision needed. Never fabricate a 30% estimate; label any non-verifiable percentage as an estimate and give method.

Publish a compact, user-visible PMO board (not just files) at entry, portfolio confirmation, meaningful workstream milestone, state change, blocker, decision request, integration transition and final handoff. Every entry includes timestamp/revision, changed statuses, what closed with evidence, what is running, what is next, and any decision requested. If no material change occurred, do not spam updates. PMO remains responsible for workers, dependencies, integration and delivery reconciliation; delegation alone is not PMO progress.

## No-silent-drop reconciliation

At every handoff, reconcile ledger IDs against the initial confirmed baseline, Plan tasks, PMO workstreams, implementation/evidence, applicable SEO/AEO and target-branch delivery. Preserve acceptance stories and any historical UAT results, but Auto does not require executed cases, synthetic fixtures or UAT handoffs; missing opt-in is DEFERRED — OWNER OPT-IN, not an unfulfilled development commitment. A newly discovered implementation gap in an already confirmed requirement is work within that requirement: link it to its existing commitment and execute it inside authorized Auto without another scope approval. Genuinely new outcomes outside the confirmed scope get new proposed IDs and owner scope decisions. Missing IDs, unowned confirmed work, stale statuses or inconsistent PR states fail the next-stage entry gate until resolved. Snapshots of ledger and coverage are included with Capture, Plan, PMO and Delivery historical HANDOFFs; preserve superseded state in history.

In active AUTO FORCE, follow [Propose missing definitions and solutions](PHDK_AUTO_CONTINUITY.md#propose-missing-definitions-and-solutions) for each gap in an authorized commitment. Retain its ID, recover relevant current rules and decisions, define the missing behavior with reasonable safe reversible defaults and useful configuration, record rationale/acceptance criteria, and implement what is inferable within that scope. Missing routine details or implementation complexity do not create a new commitment or justify recommending "exclude/defer for now" to close the goal. A real owner-requested scope reduction remains valid and must retain its decision history.

A genuinely new outcome or indispensable material decision outside what the mandate resolves remains proposed or specifically unresolved. Present a concrete recommendation with its impact instead of asking the owner to define everything, and continue independent authorized commitments. This rule does not confirm new scope through silence, override a true user decision or activate implementation for standalone Capture/Plan, bare Check or audit-only work.

## Terminal gate: fail closed

Before saying Auto or Delivery is COMPLETED, generate `PHDK_COMPLETION_AUDIT.md`:

1. Enumerate every CONFIRMED commitment, its permitted development evidence, documented acceptance criteria, separate UAT status and final disposition; compare initial inventory and planned tasks against delivered work.
2. Reconcile every in-scope branch and PR (including those created by workers): OPEN, DRAFT, MERGED or CLOSED WITHOUT MERGE; confirm real merge SHA and exact remote target revision when available.
3. Identify all unmerged PRs, unfinished authorized tasks, failed permitted checks, actual blockers, and missing required historical handoffs. Separate optional UAT NOT RUN and its deferred handoffs from development completion; historical acceptance failures do not reopen the goal. An open PR is never evidence of completed target-branch delivery.
4. For each unresolved item, either complete the authorized action through normal controls or record its exact blocker, owner, next action and affected commitment. Do not silently defer/cancel or treat missing permissions as success.
5. Declare **COMPLETED** only if all confirmed in-scope commitments are verified DONE, the intended target is verified, required reviews/checks have passed, no in-scope PR remains open/unmerged, and the archive is complete. Otherwise terminal status is **BLOCKED** or **PARTIALLY DELIVERED**, never successful completion. An explicitly owner-approved scope reduction is recorded as a decision and audited against the revised baseline; do not rewrite history to manufacture 100%.

Show a final user-facing reconciliation table with confirmed/done/blocked/deferred/cancelled, each outstanding ID and its reason, PR states and merge SHAs, version/target SHA, validation and next owner action. The end of a conversation never turns unfinished work into DONE.

## Regression scenarios required for PHDK standards review

- Seven confirmed features, five implemented: completion gate rejects DONE and lists two missing IDs.
- Two PRs remain OPEN even with UAT PASS: completion gate rejects DONE and lists both PRs.
- Four workstreams, one blocked: PMO dashboard reports verified denominators, blocker and decision, not invented percentages.
- Owner adds a defect after initial portfolio discovery: new ID flows Capture/Plan/PMO and cannot disappear.
- Owner explicitly defers an item: retain original ID, owner decision and revised baseline, distinguish deferred from delivered.
- A stage reuses a snapshot while requirements change: reject stale upstream handoff and reopen affected stages.

For documentation-only edits, review these scenarios against the normative contracts; do not claim automated tests ran unless a harness actually executed.
