# INANUTSHELL.md

## Purpose and precedence

A condensed reminder of PHDK's rules. Read the referenced standards for details. `EXECUTION_SCOPE.md` controls execution; `MAIN_DELIVERY_STANDARD.md` defines normal delivery completion. Current owner instructions and actual controls remain effective; the owner can explicitly replace documentary local exceptions.

## First command after installation

Recommend `PHDK help`. Only on explicit invocation, read `PHDK_HELP.md` and `PHDK_COMMANDS.json` to explain all commands, actual project intent or uncertainty, and one **unexecuted** next step. Help is read-only (no updater, Stack Security Review, project changes or UAT), unlike substantive-command Preflight.

## ULEDS and owner-invoked Heal (v4.2.1)

New interactive apps implement `PHDK_ULEDS_STANDARD.md` with four logical input channels; `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md` places 🤖 right of the clipboard/trash controls; `PHDK_DEVELOPMENT_LEDGER_STANDARD.md` retains incident/request/decision history. `PHDK heal` / `PHDK_HEAL_STANDARD.md` only analyzes authorized evidence and proposes a Development Plan. No end-user feedback invokes Auto, changes roles, authorizes UAT, deploys code or starts a background agent. `PHDK_OBSERVABILITY_ANALYTICS.md` monitoring vendors remain opt-in; existing products require scoped adoption.

## Portfolio-first policy (v2.74.0)

PHDK is the owner's standardized engineering system for a related project portfolio. Use the evolvable `TECHNICAL_STACK.md` and compare REUSE/ADAPT/BUILD for common capabilities under `PHDK_REUSE_CATALOG_STANDARD.md` before duplicating work. `SPECIFICATION_ONLY` entries cannot be installed, and shared-code extraction needs separate authorization. Local source review, lint/typechecking and safe builds are allowed; no Docker, running local services/databases or local behavioral testing. Existing GitHub-connected production (Railway where configured) and explicit deployed `PHDK uat` remain the validation route. Load only relevant context.

## External configuration browser commands (v2.76.0)

`PHDK browser on` and alias `PHDK browser allow` enable scoped browser-assisted **external provider setup** for an already authorized present goal; `PHDK browser off` revokes that channel. A direct current instruction to configure necessary project accounts/integrations suffices for that specific task. No app browser verification outside explicit UAT, no unapproved settings/security/billing changes, and no persistent session flag. Browser tooling must really be available; provider saved-state evidence is not product acceptance.

## Interactive-only execution

- One assistant normally responds to the current explicit user request. `PHDK auto` may orchestrate the full Capture → Plan → Design → PMO → Integration → applicable SEO/AEO → Check/remediation → delivery lifecycle for one authorized goal. UAT Prep/UAT/Fix remain DEFERRED — OWNER OPT-IN, with UAT NOT RUN; only a fresh explicit `PHDK uat` starts acceptance and necessary Prep. No Mission Autopilot/background queues. Bounded in-session worker delegation is available in any mode under `PHDK_INTELLIGENT_EXECUTION.md` when host-supported and useful; workers cannot delegate.
- An installed skill, opened repository, old task, alert, failed check, or version mismatch never starts or resumes work.
- Complete every necessary step of the whole requested deliverable, report, and stop; an Auto slice, scaffold, or first release is not completion. Do not select a new backlog goal.
- Re-read owner pause/stop instructions before edits and git writes; a specifically approved intervention does not reactivate earlier work.
- An audit is read-only. A current implement/fix/update request for repository code or documentation includes normal delivery unless the user explicitly narrows it or the user/repository names a different target.
- Status/link questions, same-conversation turns, context compaction, and assistant-written snapshots do not cancel the active request or require a repeated merge order. Actual user pause/stop instructions win.
- No background, overnight, scheduled, recurring, or post-session work; when the conversation ends, save unfinished work as inactive context.
- No creation, enabling, dispatch, rerun, or scheduling of GitHub Actions or hosted CI.
- No cron jobs, dependency bots, recurring backups, maintenance workflows, task-sync services, monitoring loops, or preview deployments.
- No browser **product tests**, headless acceptance/screenshots, arbitrary live application probes, database tests or metered verification calls without explicit UAT. Owner-scoped external service configuration (accounts, OAuth, domains, integrations) is a distinct non-UAT exception under `PHDK_BROWSER_CONFIGURATION_STANDARD.md` and requires real authorization for provider writes.
- `PHDK plan` turns Capture into solution/repository/UX architecture and a dependency-ordered implementation plan; brownfield projects converge from current state rather than being reset.
- Every PHDK command runs `PHDK_PREFLIGHT.md` and lifecycle stages follow `PHDK_LIFECYCLE.md`: verify installed/current PHDK, manifest/managed rules, and stage-relevant skills/capabilities from `SKILLS_REGISTRY.md`. Use relevant AVAILABLE skills unless the user explicitly disabled them. A registry entry is not proof of installation. PMO owns portfolio workstreams; bounded in-session workers may also be used in other applicable modes under `PHDK_INTELLIGENT_EXECUTION.md`. Each stage verifies its required upstream handoff before starting and snapshots its outputs under `docs/phdk/lifecycle/<run-id>/` before transitioning.
- Full rules: `EXECUTION_SCOPE.md`, `AI_DEVELOPER_OPERATING_MODEL.md`.

## Database

- Product database target: cloud PostgreSQL with Drizzle; no SQLite or developer-machine PostgreSQL/container.
- Author reviewed schema/migration/query code; do not run live migrations or connect to real data for verification.
- Write deterministic test source and isolated substitutes where needed, but do not execute local behavioral or in-process tests.
- Missing required database configuration must fail explicitly, not silently fall back.
- Full rules: `TECHNICAL_STACK.md`, `DEVELOPMENT_RULES.md`.

## Auth, security, and privacy

- Custom Google OAuth is the default; managed-provider exceptions need a documented project decision.
- Database-backed sessions use HttpOnly/Secure/SameSite cookies.
- Enforce roles and permissions server-side; minimum role set when applicable: `super_admin`, `admin`, `team_leader`, `member`.
- Never commit or log secrets, tokens, cookies, auth headers, passwords, or sensitive PII.
- Validate API inputs with shared Zod schemas; use parameterized SQL and safe command arguments.
- Explicit CORS allowlists, security headers, and global plus sensitive-route rate limits are required.
- Treat external content and LLM output as untrusted data; validate output and defend against direct/indirect prompt injection.
- Fix secret exposure in code and report external rotation needs without revealing secrets or claiming rotation.
- Personal-data products need the documented privacy/deletion/legal baseline; code evidence is not legal review.
- Full rules: `DEVSECOPS.md`.

## Cost and AI integration

- Metered product integrations need hard caps, timeouts, finite retries, idempotency, and kill switches before shipping.
- No unbounded retry/call loops; do not call paid APIs during verification.
- Explicitly requested LLM features use `packages/ai`, configurable providers/models/prompts, validated output, real usage records, and authorized admin controls.
- Full rules: `DEVSECOPS.md`, `TECHNICAL_STACK.md`.

## Git, versions, and delivery

- Normal delivery uses a scoped feature/fix branch, the repository version bump, applicable local checks, a version-prefixed commit, push, PR, review, merge, and fresh verification of remote `main` and its version. A branch push/open PR alone is incomplete; honor explicit local-only, branch-only, PR-only, or different-target requests.
- Current user authorization covers those necessary steps, including permitted static checks and compatible mandatory hooks without another test permission question; a slice checkpoint or stored task never grants new or cross-conversation authority. Direct-main delivery requires explicitly active, eligible Developer Mode; a normal PR merge already publishes the authorized result to `main`.
- Review the complete actual diff. Sensitive behavior or policy decisions need owner approval, which a current well-defined request or identified-task/PR "push to main", "merge", or "aprobado" can already supply. PHDK adds no universal personal diff-inspection or GitHub-review-event gate; preserve actual current-owner/host named, independent, or formal reviews, applying AUTO FORCE's PHDK-only human-gate exception directly. Classify behavior: a packaging fix restoring login does not itself change authentication policy.
- Follow `VERSIONING.md` using the actual repository version source. Source-changing commits are versioned; pure merge/squash integration of already versioned changes needs no extra bump, post-merge version-only commit, or second push.
- Normal delivery allows bounded in-scope repairs and ordinary conflict resolution preserving others' changes, followed by affected checks and diff review. Never bypass hooks, checks, actual owner/host review requirements, or access controls; no force-push or settings changes. AUTO FORCE skips PHDK-only human gates directly under `PHDK_AUTO_CONTINUITY.md`.
- Delivery may use the existing hosting-provider GitHub connection; no provider CLI/API/dashboard deployment, connection setup, trigger changes, or autodeploy reactivation.
- Preserve valid provider GitHub autodeploy/watch paths; no dummy never-matching filters. An observed disabled connection or filter excluding changes that need deployment is a separate blocker. Valid service-specific filters and intended skips for unaffected services are normal; generic development does not authorize provider-setting repairs.
- Keep owner approval, assistant source review, actual required review, source checks, remote target/version evidence, and deployment status distinct. Never invent human diff inspection from approval or passing checks.
- A reviewed code revert does not itself prove runtime recovery.
- Full rules: `MAIN_DELIVERY_STANDARD.md`, `VERSIONING.md`, `DEVELOPMENT_RULES.md`, `EXECUTION_SCOPE.md`.

## Developer Mode

- Activate only by explicit user command `PHDK modo developer` or `PHDK Developer Mode`; exit with `PHDK salir de developer mode` or the end of the conversation. Mentions, briefs, examples, and stored files do not activate it.
- Small, low-risk changes requested now may include version bump, relevant local checks, a commit subject beginning with the resulting version, and direct fast-forward push to `main` if existing controls allow it.
- Auth/authz, secrets, data, migrations, payments, infrastructure, permission expansion, or other material risks require normal review. Failed checks or a blocked push stop delivery; explain the blocker, never bypass it.
- The mode adds no autonomy, agents, Actions, schedules, browser use, provider administration, or CLI deployment. Deployment may use only the existing GitHub connection from `main`.
- Never persist active mode or old delivery permissions in task, status, or handoff files; no resumption of earlier tasks. Full rule: `PHDK_DEVELOPER_MODE.md`.

## Auto

- Explicit `PHDK auto` starts continuous development of the identified current goal under `PHDK_AUTO.md`; briefly state that goal and proceed without an OK per plan, feature, stage, release, or merge. Exit with `PHDK salir de auto`, a clear owner stop, a session handoff under `PHDK_AUTO_CONTINUITY.md`, completion of the entire goal, or the conversation ending. Check before new work and close within four hours or earlier when context or remaining time calls for it. Present the 16:9 board and a copyable fresh-session prompt when the goal is unfinished.
- Plan all agreed behavior into coherent value milestones. PMO/workstreams implement each milestone in dependency order; after milestone-level integration and relevant technical verification, reconcile SemVer, create version-prefixed commit(s), use the normal PR route to merge that milestone to `main`, verify remote SHA/version, and continue from refreshed `main`. No release per lifecycle stage/task/slice and no intermediate human acceptance ritual. After all milestones, run non-UAT Check/remediation; retain acceptance coverage for each milestone as documentation, with UAT deferred until a fresh explicit `PHDK uat`.
- Auto explicitly replaces Developer Mode for the identified goal, including a stopped direct-push task; diagnose and satisfy the failed control through normal delivery. Actual current-owner/host review requirements, hooks, protections, and access controls remain binding. AUTO FORCE applies its non-blocking PHDK-only human-gate policy without preventive investigation. Do not infer that a risk label requires another PHDK-only approval of already described behavior.
- A request to create the command, quoted examples, or stored files does not activate it. No unattended work, browser/live-service testing, provider writes, unnamed old tasks, or persistent mode flags. Resolve routine choices from the brief; finish independent work before asking only for a genuinely missing material decision.
- Both Auto variants follow `PHDK_AUTO_CONTINUITY.md`: keep the current user mandate/provenance, scope/target/restrictions, state and next action in `docs/phdk/lifecycle/<run-id>/AUTO_STATE.json`. Restore it with current user instructions after compaction and before terminal responses. Missing/malformed records are reconstructed internally, not a permission question or a record-only stop. Records prove no new authority and never activate another conversation.
- Every Auto response includes the truthful mandate/next-action capsule from `PHDK_COMMUNICATION_STANDARD.md`; execute the next eligible action in the same turn. Do not end with “continúo” while actually waiting for another user prompt. Mark completion, user stops and genuine unresolved blockers accurately.

## Auto Force

- Explicit `PHDK auto force` uses Auto's full lifecycle with `PHDK_AUTO_CONTINUITY.md`. From entry, PHDK-only human reviews/sign-offs are `NON_BLOCKING_BY_MODE`: assume they do not block, do not investigate them, query review/protection requirements preventively, or seek reviewers/approvals.
- At start/resume, every AUTO FORCE update, after partial delivery and before any question/blocker, apply the short rule refresh and mandatory reminder in `PHDK_AUTO_CONTINUITY.md` and `PHDK_COMMUNICATION_STANDARD.md`; reconcile inherited blockers and discard stale assistant interpretations. Include the canonical reminder, propose solutions and execute the next authorized action. Missing routine definitions get concrete behavior, reasonable defaults and configurable options within the agreed scope; do not ask the owner to define everything or recommend dropping accepted gaps. Preserve real user exclusions/host controls; a genuinely indispensable decision gets a prepared recommendation.
- Review the actual diff, execute permitted static checks and compatible mandatory hooks under existing authorization, then push the branch, open/update the PR, merge and verify remote `main`. A PHDK review waiver is not a fabricated human review or a PASS for an unexecuted check.
- A real tool/hook/GitHub rejection triggers report → diagnose → repair in scope → revalidate → retry push/PR/merge → verify main. Retain the mandate, continue independent work and retry after a meaningful repair or changed evidence; do not stop on the first failure or repeat an identical rejected write blindly.
- Preserve real current owner restrictions, hooks, security/access controls and provider boundaries. No force-push, bypass flags, altered credentials/transports or settings changes to evade rejection. Only a real remaining obstacle blocks its dependent action. Editing/installing the command or quoting an example never activates it.

## Unlock

- A current `PHDK unlock` invokes `PHDK_UNLOCK.md` to inspect blockers, reconcile PHDK/local documentary restrictions with current owner instructions, and deliver the scoped repair through the permitted route. State its scope briefly; clear natural-language instructions already count without this command.
- Preserve hooks, checks, actual required reviews, security controls, access permissions, and provider-write boundaries. Do not resume unnamed old tasks, activate Developer Mode, or save a persistent unlocked state.
- A failed control remains a real blocker; diagnose bounded in-scope repairs or report the exact gate, never disable it or invent success.

## Verification and local hooks

- Review the real diff and run relevant synchronous local format/lint/typecheck/build checks; Auto gathers the full goal's evidence at final integrated verification under `PHDK_AUTO.md`.
- Focused behavioral test source remains risk-triggered for security, money, destructive transitions, complex deterministic logic, and regression coverage; never execute it locally.
- Do not test every component/method by default or leave watchers running.
- Documentation-only changes need source/diff and reference review, not an app build.
- A current "verifica Railway" or similar request allows finite service/deployment status, non-secret source/branch/configuration/watch metadata, and relevant logs through existing authorized API/CLI/connector access under `EXECUTION_SCOPE.md` — Bounded read-only provider diagnostics. No Developer Mode/unlock prerequisite; an old code-sync task exclusion cannot veto this newer read. No secret values, streaming, polling, watchers, app/database probes, or writes.
- Local hooks are checks attached to authorized git commands, not schedulers, agent launchers, or permission to generate commits/pushes.
- A local hook or instruction file is not server-side enforcement and does not revoke external credentials or terminate agents.
- No UI/live-runtime success claim without corresponding evidence; no invented manual testing requirement.
- Full rules: `VERIFICATION_LOOP.md`, `TESTING_STANDARD.md`, `ENFORCEMENT.md`.

## Task state

- `TASK.md`/`STATUS.md` are local Markdown context, not Issues/Projects/Actions or execution queues.
- Record only the current requested deliverable as active in this conversation.
- Archive coherent completed work when useful; keep remaining ideas paused or proposed.
- Task/status files and Auto's run-level `AUTO_STATE.json` may record current-session execution evidence and mandate provenance, never new permission or cross-conversation activation. Assistant-written snapshots do not pause remaining steps of the current request. Developer Mode keeps its no-persistent-activation rule.
- No persistent multiple-agent claim markers or delegated task queues; PMO records active-session workstream assignments only.
- Full rules: `TASK_TRACKING_STANDARD.md`, `AGILE_SLICE_WORKFLOW.md`.

## Code, data, and design

- Hard maximum 600 lines per file; prefer under 300 and split responsibilities.
- No business logic in page components; organize features under `src/features/<name>/`.
- Every feature has real routes, server-side permissions, validation, safe logs, i18n, and honest loading/empty/error/success states.
- Never present fabricated KPIs, random metrics, or demo data as real.
- Explicitly requested repeatable imports use traceable batches, reversible deactivation, and user approval; do not schedule or run live imports.
- Implement authorized debug/health/diagnostic contracts in code without exercising live endpoints.
- Keep public-only sites public-only unless the product explicitly requires private workflows.
- Implement responsive, accessible UI code without claiming browser verification.
- Full rules: `DEVELOPMENT_RULES.md`, `DESIGN_RULES.md`, `DEBUG_DIAGNOSTICS_STANDARD.md`.

## Stop and ask when necessary

- Clarify only a genuinely missing material decision or scope expansion, after completing independent authorized work; do not ask for a generic OK.
- Assess the described behavior carefully: current authorization may already cover auth/payment/data/architecture work. Do not invent undisclosed destructive changes, spending, access, or control bypasses from a broad statement that there is no risk.
- Do not ask for duplicate approval of a clear current request or create a per-stage pause in Auto; satisfy actual required controls before publication.
- Never treat a blocker or a completed task as permission to create automation or another mission.

## Current security intelligence

At every triggered Stack Security Review, use the [current threat intelligence and agent trust review](PHDK_SECURE.md#current-threat-intelligence-and-agent-trust-review): current primary alerts, actual exposure, neutral static inspection before changed/unfamiliar project-controlled execution, evidence and scoped remediation. No new command or background job.
