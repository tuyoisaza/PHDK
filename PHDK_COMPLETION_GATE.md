## Cumulative Auto completion proof (v5.1.0)

For an Auto/Force run, completion evidence v2 additionally records `execution_mode: auto | auto_force`, the actual `run_id`, and `continuity` with `state_file`, `baseline_commit` (full 40-character Git SHA) and `baseline_path`. `state_file` is relative to the evidence directory; `baseline_path` is relative to the repository root in that pinned commit. No absolute paths, traversal or escaping symlinks. Choose the baseline from the original current-run scope checkpoint, never a convenient later reduced plan. The checker requires it to be an ancestor of, and different from, the closing merge; it reads that blob locally without fetching. Missing objects require normal bounded Git evidence recovery, never a fabricated baseline.

Run `phdk_completion_gate.py --evidence <file> --auto-state <relative-run-state> --profile security-maintenance --claim goal` for Auto/Force whole-goal closure. The explicit state argument cannot replace the baseline proof. Auto goal claims require security-maintenance coverage; an execution_mode/run_id/continuity record also activates the continuity check without the flag. Non-Auto evidence v2 stays compatible and does not inherit unrelated historical runs. Omitting the actual mode/state or claiming a smaller profile to evade the active goal is forbidden.

The [additive AUTO_STATE contract](PHDK_AUTO_CONTINUITY.md#additive-auto_state-scope-contract) preserves original plus added commitment IDs, owner-authorized reductions and historical milestone mappings. `required_commitments` must equal the active cumulative set and every state/evidence commitment disposition must agree. No unresolved commitment, milestone or execution step can coexist with a goal claim; source publication and whole-goal completion have separate enums. A reduction retains removed records and actual owner evidence, never a silent delete. A partial `--claim delivery` may retain pending work with a truthful next action; it cannot claim COMPLETE or NONE while that work remains.

A whole-goal record uses goal_status COMPLETE only after actual completion evidence exists. It is a post-delivery assertion to validate, not permission to stop before validation. The helper's PASS still cannot authenticate conversation quotes, source references, technical assessment quality or production protection. Independent full-scope reconciliation remains mandatory. A true owner stop remains effective; a saved state never reactivates an old mission.

`phdk_continuity_validate.py` is distributed atomically with the completion checker and Auto advisor. Canonical and installed-layout checks must reject its absence. Unknown/custom completion labels, malformed histories, overwritten baseline IDs, missing older milestones, cross-run substitution and pending standard-application choices must fail closed. Reconstruct missing bookkeeping internally within the live mandate, preserving actual exclusions and without ceremonial approval or unauthorized UAT.

# PHDK Verified Completion Gate

## Documentation consistency at completion (v2.73.0)

For a goal that creates or materially revises durable project documentation, include [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md) compliance in the actual scoped diff/evidence: versioned paths and IDs, updated generated `docs/INDEX.md`, links to current `TASK.md`/milestones and truthful source, validation, merge and deployment status. Use the vendored `scripts/phdk_docs_audit.py --root . --check` where available. A docs audit is not execution proof or authorization for UAT. Untouched legacy documents remain compatible; no bulk rename or additional completion ceremony.

## Critical-change evidence and Auto learning closeout (v2.78.0)

For applicable material integrity/value/access/continuity risk, reconcile the existing plan's contract under [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) with actual source and permitted evidence. Report TECHNICALLY_DELIVERED, ACCEPTED, CUTOVER_AUTHORIZED and CUTOVER_EXECUTED independently in the existing delivery report; these supplemental labels do not replace the machine-readable schema or its required checks. A development-only goal does not require optional UAT/cutover, but an explicitly included operational transition remains unfinished until actually delivered. A source merge/autodeploy that would trigger an unauthorized critical effect blocks that dependent publication operation; it is not merely deferred UAT.

Auto/Force also include the bounded retrospective required by [PHDK_RETROSPECTIVE_STANDARD.md](PHDK_RETROSPECTIVE_STANDARD.md). Prepare it with the final authorized source change and, after the actual publication attempt, report its path/status and evidence-based proposals. Review findings do not authorize canonical changes, new environments or runtime tests. Approval or implementation of recommendations is not a new completion gate; missing retrospective persistence is disclosed without retroactively revoking verified source delivery. Keep final merge evidence in the existing post-merge artifact, not a recursive report-only commit.

## Principle
An assistant may not equate effort, local edits, a passing formatter, an unmerged PR, or an optimistic status summary with successful delivery. For any current task whose target is remote `main`, COMPLETED requires independently verified delivery and relevant validation. This extends `MAIN_DELIVERY_STANDARD.md`, `PHDK_COMMITMENT_STANDARD.md` and `PHDK_DESIGNER_MODE.md`; it does not authorize background activity, bypass permissions, or silently start another task.

## Mandatory evidence contract

In `PHDK auto force`, apply `PHDK_AUTO_CONTINUITY.md`: PHDK-only human/manual/formal review waits are `NON_BLOCKING_BY_MODE` without preventive review/protection research. Completion still needs technical diff review, actual required checks, merge and remote readback; record assistant review honestly. Generic references to reviews or human judgment below do not create a FORCE human gate.

Before declaring COMPLETED, create or update `PHDK_DELIVERY_EVIDENCE.json` in the target project (or another documented, stable project-local evidence path). Use the JSON schema below, with evidence based on actual results, not invented PASS statuses. This is a machine-checkable release record, not a substitute for human judgment.

```json
{
  "version": "2",
  "profile": "delivery",
  "required_commitments": ["DELIVERY-1"],
  "commitments": {"DELIVERY-1": {"status": "DONE", "evidence": ["actual diff and verified target"]}},
  "goal": "current owner-authorized goal",
  "target_branch": "main",
  "expected_version": "0.1.1",
  "version_file": "VERSION",
  "merged_commit_sha": "actual remote main merge commit full SHA",
  "pr_url": "https://github.com/owner/repo/pull/123",
  "checks": {
    "lint": {"status": "PASS", "evidence": "command and result"},
    "typecheck": {"status": "PASS", "evidence": "command and result"},
    "build": {"status": "PASS", "evidence": "command and result"},
    "source_review": {"status": "PASS", "evidence": "reviewed diff, scope coverage and findings"}
  },
  "acceptance": {
    "status": "UAT NOT RUN",
    "disposition": "DEFERRED — OWNER OPT-IN",
    "evidence": "No explicit PHDK uat invocation for this Auto delivery; no acceptance executed"
  }
}
```

Put only actually mandatory, permitted delivery checks in `checks`; adapt the example to the real repository and record actual evidence. Use `NOT_APPLICABLE` with a specific documented explanation only if a check truly does not apply. Use `BLOCKED` when a required check could not be performed; never mark it PASS, remove it or move it into another field to evade an actual owner/host control. Local runtime tests remain prohibited by `PHDK_PRODUCTION_VERIFICATION.md`.

Auto/Force record optional acceptance separately, as shown in `acceptance`: `UAT NOT RUN` with `DEFERRED — OWNER OPT-IN`. Do not insert deferred Prep/UAT/Fix into mandatory `checks`, label them PASS/NOT_APPLICABLE, require browser evidence for development completion, or invoke them to satisfy this verifier. Only explicit `PHDK uat` starts acceptance and its necessary preparation; `UAT_STANDARD.md` governs separately authorized Fix. Once UAT is explicitly initiated, record real acceptance and cleanup outcomes, including any BLOCKED/MANUAL browser limitation, before claiming that acceptance complete. Existing independent owner/host delivery requirements remain binding. PHDK lifecycle may store evidence in its existing DELIVERY_REPORT and completion audit too, but the machine-readable evidence is mandatory when the gate applies.

An Auto session handoff under `PHDK_AUTO_CONTINUITY.md` records unfinished commitments and leaves this whole-goal completion gate pending. Keep the handoff image and resume prompt distinct from proof of delivery.

For implementation goals, independently reconcile the complete in-scope intent/requirements against actual source and permitted verification evidence in `PHDK_COMMITMENT_COVERAGE.md` and `PHDK_COMPLETION_AUDIT.md`. Retain acceptance criteria and user stories as documentation; incorporate actual acceptance evidence only when separately authorized and performed. A plan, scaffold, mock-only flow or passing documentation check cannot establish implemented product behavior. Missing required code remains unfinished; deferring UAT does not excuse implementation gaps. Conversely, unexecuted optional acceptance does not reopen completed development. The mechanical verifier does not inspect product completeness; this source/requirement reconciliation remains mandatory even when the script passes. Report development delivery separately from behavioral acceptance.

## Deterministic gate
Run `python phdk-standards/scripts/phdk_completion_gate.py --evidence PHDK_DELIVERY_EVIDENCE.json` from the target repository when Python and a networked git remote are available. The evidence may specify `version_file` and, for JSON sources, a dot-separated `version_property`; plain-text version files need no property. For example, `services/web/package.json` with `version_property: "version"` reads the package's canonical version. `--version-file` and `--version-property` provide explicit CLI overrides when required. The script independently reads the remote target ref and selected version source; it rejects missing evidence, BLOCKED/FAIL checks, unsafe paths/properties, missing JSON properties, version mismatch, missing/invalid SHA, missing PR URL, and unverified remote delivery.

If tooling or network prevents the gate from executing, record BLOCKED and preserve concrete commands/output; do not declare COMPLETED. A script PASS verifies stated mechanical conditions, not visual quality, user acceptance, hosting deployment, PR review protections, or every scope commitment. The agent must still inspect the PR state, required approvals, task ledger and actual diff under the existing standards. Review UAT evidence only for an explicitly initiated acceptance scope; its absence during Auto is the separate deferred outcome above.

## Post-merge local workspace evidence (separate from remote completion)

After remote-main delivery proof, record `LOCAL_MAIN` and `LOCAL_CLEANUP` under `PHDK_GIT_WORKSPACE_CLOSEOUT.md` whenever a usable local checkout exists. Run the vendored `scripts/phdk_git_closeout.py` where supported to verify fast-forward and matched local/remote SHA and to retire only safe merged worktrees/branches. If checkout is unavailable, mark NOT_APPLICABLE_REMOTE_ONLY; if it is dirty/divergent or cleanup is unverified, mark BLOCKED/RETAINED_WITH_REASON and do not claim a tidy local workspace or start new local milestone branches. This is independent of the existing five proofs of remote source publication, so a successful remote PR merge is never retroactively mislabeled unmerged because an agent lacked access to the owner's PC. Never add a redundant post-PR main push.

## Historical/remote branch hygiene reporting

During an authorized local Auto/Force run after adoption, independently record the bounded historical Git inventory and cleanup outcomes without treating them as a new source release. After each published milestone, record REMOTE_BRANCH as DELETED_VERIFIED, ALREADY_ABSENT, RETAINED_WITH_REASON or NOT_APPLICABLE_REMOTE_ONLY based on actual live GitHub/Git evidence. LOCAL_MAIN/LOCAL_CLEANUP remain independent of the five existing remote publication proofs. A branch that has advanced, is active, has an open PR, or has unknown/dirty local content is retained, not a source-publication failure or a reason to force-update refs.

## Recovery policy
A recoverable tool failure triggers report → investigate the observed cause → repair → revalidate → retry push/PR/merge → verify `main`, under `PHDK_AUTO_CONTINUITY.md` for Auto/Force. A first rejection never revokes the goal's authorization. In particular pnpm non-TTY workspace reconciliation is a packaging/tool invocation problem to diagnose, not automatically a terminal git blocker. Check lockfile/tool versions, repo-local bin and hooks, repair compatible in-scope invocation and retry. Preserve unrelated work and hooks. Do not force-push, use --no-verify, weaken actual enforcement, or endlessly repeat the same failed command. Isolate a genuinely unresolved operation only after permitted repairs and independent work are exhausted. PHDK-only human reviews never justify BLOCKED in FORCE.

## Composite upgrade goal before final close (v2.92.1)

A verified PHDK standards PR is a milestone, not automatic completion of the compound Upgrade Force goal. Before reporting complete, reconcile the actual source, security, Check, deployment and cleanup obligations against executable AUTO_STATE steps and unresolved_commitments; the read-only Auto advisor rejects a stale completed flag when pending steps remain. Preserve PARTIALLY DELIVERED or the honest session handoff status when necessary. An upstream version observed after the pinned release is informational only for a fresh invocation. No automatic UAT, new provider write or review waiver is implied.

## Final state
Always report: COMPLETE, PARTIALLY DELIVERED or BLOCKED; scope commitments; applicable check results; remote target SHA/version; PR URL and merge status; unresolved blockers. Never write COMPLETE when the mechanical gate fails or any required scope item remains unmerged.

## Security coverage contract v2

For new whole-goal completion records use `version: "2"`, `profile: "delivery"` or `"security-maintenance"`, `required_commitments` (unique confirmed baseline IDs) and a `commitments` mapping with exactly those IDs. Each entry has `status: DONE | PENDING | BLOCKED` and nonempty `evidence` references. Keep the baseline linked to the existing ledger and scope decisions; the checker cannot discover a deliberately omitted requirement. A DONE commitment requires actual scoped delivery, not merely a proposed action.

All existing remote/version/check fields remain required. `--claim goal` is the default. `--claim delivery` verifies only publication of a scoped milestone and permits disclosed pending obligations; its PASS never closes the goal. Legacy version-1 records are accepted only for this delivery claim. This v5 breaking goal-evidence contract preserves explicit legacy source-delivery validation: migrate active goal records before claiming completion; do not rewrite historical evidence or reopen old goals. Use `--profile security-maintenance` for applicable security goals to reject a downgraded profile. The command's profile must be chosen from the actual user mandate and applicable Auto/Force obligations, never to evade findings.

The `security_review` object is mandatory for that profile:

- `repository_sha`: reviewed source revision (40 lowercase hex characters), `reviewed_at`: ISO date, `input_evidence`: nonempty references to input hashes, resolved locks, advisory dates and reviewed components. This source may precede the merge SHA; confirm the relevant inputs stayed unchanged or refresh the review.
- `categories`: exactly `runtime`, `dependencies`, `frameworks_native`, `build_images`, `data_engines`, `cryptography`.
- Each category records `applicability: APPLICABLE | NOT_APPLICABLE`, `rationale`, nonempty `evidence`, `evaluation: COMPLETE | INCOMPLETE`, `conclusion`, `authorization`, `implementation`, `verification`, `next_action`, `remaining_authorized_actions` (nonnegative integer), and `disposition: RESOLVED | PENDING | DECISION_REQUIRED | EXTERNAL_EVIDENCE | OUTSIDE_SCOPE`.
- A `NO_COMPATIBLE_CHANGE` conclusion additionally requires nonempty `support_research`. COMPLETE research still needs independent quality review, including both endpoints and alternatives. All evidence references must identify dated, relevant sources rather than placeholders in a real record.
- EXTERNAL_EVIDENCE and OUTSIDE_SCOPE additionally require `independent_work_complete: true` and `boundary` identifying the precise authority/access limitation. OUTSIDE_SCOPE also requires a concrete `proposal` and the [owner_choice record](PHDK_SECURE.md#nonautomatic-standard-application-decisions-v510); it cannot accept material risk or remove a confirmed in-scope obligation. See [Secure dispositions](PHDK_SECURE.md#evidence-bounded-security-completion-v500).
- An applicable runtime category explicitly records boolean `node_present`. If true, `major_assessment` includes positive integer `current_major` and `target_major`, `target`, `framework`, `native_addons`, `dependencies`, `build_host`, `rollback`, `recommendation`, and nonempty `evidence`. Investigate the current preferred target without automatically changing the runtime major; a completed assessment with differing majors needs the Secure owner_choice record.
- Applicable cryptography requires `crypto_inventory`, a local path relative to the evidence file's directory (no absolute paths, parent traversal or escaping symlinks), and `crypto_coverage`, keyed by **every** inventory boundary ID. The inventory is the existing project-owned v1 record; do not copy it. Its source SHA must match the review. The shared crypto validator checks its structure and exception expiry.
- Each boundary assessment has `evaluation`, nonempty `research` references for both peers/support, `next_action` and `action: DONE | NONE | AUTHORIZED_PENDING | DECISION_REQUIRED | EXTERNAL_EVIDENCE | OUTSIDE_SCOPE`. Unknown support cannot be declared DONE/NONE. EXTERNAL_EVIDENCE for an UNVERIFIED boundary requires `independent_work_complete: true` and a concrete `boundary`. OUTSIDE_SCOPE requires the same independent-work, boundary and proposal evidence as category dispositions; it does not accept residual risk. A known PQC_GAP cannot be disguised as deferred observation. PQC_IMPLEMENTED need not become PQC_VERIFIED for source-only completion; preserve the actual inventory status.

A goal claim rejects missing categories/commitments/inventory boundaries, incomplete evaluations, remaining authorized actions, pending in-scope decisions, invalid inventories, mismatched revisions and unsupported negative conclusions. A partial delivery claim still validates declared structure and contradictory evidence but permits explicitly pending work. The existing security release gate remains independent: partial delivery never waives confirmed Critical/High controls.

Run the installed tool with:

```sh
python phdk-standards/scripts/phdk_completion_gate.py --evidence PHDK_DELIVERY_EVIDENCE.json --profile security-maintenance --claim goal
```

`phdk_security_coverage.py` and `phdk_crypto_validate.py` are mandatory companion modules shipped atomically with the completion checker. Their offline validation cannot authenticate sources, discover all services, prove technical compatibility, approve risk or establish deployed protection. Independently reconcile the actual ledger, source diff, PR merge and security evidence. Optional UAT remains outside mandatory development checks.
