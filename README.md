**Cumulative closure and owner choices (v5.1.0):** [Auto continuity](PHDK_AUTO_CONTINUITY.md) preserves original and added commitments; [completion proof](PHDK_COMPLETION_GATE.md) cross-checks a pinned Git baseline so a finished subtask cannot hide earlier work. [Secure](PHDK_SECURE.md) requires a concrete owner question after assessing nonautomatic standards such as Node major migration, while reusing existing explicit decisions. No automatic migration, UAT or downstream rollout.

**Evidence-bounded security closure (v5.0.0):** [Secure](PHDK_SECURE.md) maps six review categories and all cryptographic boundaries to existing commitments. [Completion evidence v2](PHDK_COMPLETION_GATE.md#security-coverage-contract-v2) rejects omitted evaluations and unresolved authorized work, while separating partial publication from goal completion and deferred external verification. No automatic migrations, UAT or downstream adoption.

**Post-Quantum by Default (v4.4.0):** [PHDK cryptography](PHDK_CRYPTOGRAPHY_STANDARD.md) requires actual supported, maintained and interoperable PQC in applicable authorized implementations, with evidence-backed compatibility exceptions. Prefer native TLS 1.3 / X25519MLKEM768; track each termination boundary and distinguish configured capability from effective protection and authentication. Reuse one project-owned inventory across Plan/Auto/Secure/Check/Upgrade. Includes [native reference configurations](examples/cryptography/README.md), a versioned schema and an offline evidence-consistency validator. No new command, provider, automatic UAT or downstream migration; publishing this standard does not claim any existing product is PQC-protected.

**Juleth voice input (v4.3.0):** Every new interactive PHDK product with the 🤖 Continuous Improvement drawer includes **microphone dictation** alongside typing inside the support composer, with browser/permission detection, editable transcript, manual submission, transparent privacy disclosure and typed-text fallback. The shared four-element top-left widget does not change. Browser speech can use a remote provider; PHDK does not store raw audio or mandate a paid AI service. Existing apps adopt only through a separately authorized implementation; this standards release is not a deployed bot. [Support contract](PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md).

**ULEDS portfolio coherence (v4.2.1):** Reconciles [ULEDS](PHDK_ULEDS_STANDARD.md) and [PHDK heal](PHDK_HEAL_STANDARD.md) across onboarding, UX/Design, security, PMO, tests, Help, quality and reuse. The optional `PHDK_OBSERVABILITY_ANALYTICS.md` standard is now vendored, without auto-enabling monitoring. New catalog candidate `starter.uleds-continuous-improvement` is **SPECIFICATION_ONLY**, not a released module. The offline event validator now rejects malformed, untrusted event payloads consistently with its JSON Schema. The shared `vX.Y.Z [clipboard] [trash] [🤖]` widget remains mandatory in new interactive apps; PHDK heal remains read-only planning. This release does not create servers, collect existing customer data, launch UAT or upgrade downstream products.

**ULEDS and Continuous Improvement (v4.2.0):** New interactive PHDK products must implement [ULEDS structured events](PHDK_ULEDS_STANDARD.md), the durable [Development Ledger](PHDK_DEVELOPMENT_LEDGER_STANDARD.md), and the [always-visible 🤖 support launcher](PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md) immediately right of the version / clipboard / trash actions. Four logical inputs: client failures, backend/build/deploy incidents, support conversations, contextual element feedback. The new owner-invoked `PHDK heal` only correlates authorized evidence and proposes a prioritized, RBAC-reviewed Development Plan; it **does not execute** changes. No background agent, new paid monitoring, hosting, provider operations, automatic UAT or downstream rollout occurs merely because standards are released. [Heal contract](PHDK_HEAL_STANDARD.md).

**Scoped read-only database diagnostics (v4.1.0):** During a current authorized development/investigation task that genuinely requires deployed data, use the [database-access standard](PHDK_DATABASE_ACCESS_STANDARD.md) to inspect a precisely identified environment through an existing private connection or approved ephemeral tunnel, under least-privilege read-only permissions, finite SQL limits and verified cleanup. No new PHDK command, public TCP exposure, schema/data writes or automatic UAT; live functional testing remains explicit-only. The `PHDK test` local profile remains hermetic. No new hosted infrastructure or access is created by adopting this standard.

**Upgrade Force now requires Auto Force confirmation (v4.0.0):** `PHDK upgrade force` synchronizes/reviews/publishes PHDK standards, then shows the proposed goal and asks `¿Quieres ejecutar PHDK auto force ahora? (Sí/No)`. Auto Force starts only on a fresh affirmative reply. No response or "No" ends with the upgrade completed; it never starts background development. The FORCE bypass of routine reviews does not waive this command-entry gate. [Upgrade contract](PHDK_UPGRADE.md).

**Universal PHDK test automation (v3.4.0):** `PHDK test` uses a vendored Python runner plus a project-owned test manifest. Native lint/typecheck/build and **hermetic local unit/contract tests** run in a finite foreground budget with one PASS/FAIL/BLOCKED/NOT_RUN report; real product API/browser/UAT remains separately explicit-only. No per-project test infrastructure or automatic hosted CI. See [test automation standard](PHDK_TEST_AUTOMATION_STANDARD.md).

**Delivery stop-loss (v3.3.0):** Auto and Auto Force work on **one value milestone at a time**, safely integrate it via PR/merge and verify remote main before expanding. The existing read-only advisor reports **FOCUS_DELIVERY** (45 active minutes/large product diff), **RECOVER_DELIVERY** (75 minutes), **DELIVERY_STOP_LOSS** (120 minutes), or sooner from actual host allowance. Carry the delivery window across sessions; stop speculative allowance consumption without a verified merge. No unsafe forced publication, automatic UAT, background agent or downstream update. [Standard](PHDK_DELIVERY_STOP_LOSS_STANDARD.md).

**Remote Git branch preservation (v3.0.1):** PHDK's Git hygiene is local-only: safe local main fast-forward and retirement of verified clean merged local branches/worktrees. `scripts/phdk_git_history_cleanup.py` reads remote PR/ref evidence but never pushes or deletes GitHub branches; `RETAINED_BY_POLICY` is a successful outcome, not an incomplete-cleanup gate. Remote deletion requires a separate explicit owner request naming its target. [Closeout standard](PHDK_GIT_WORKSPACE_CLOSEOUT.md).

**Hybrid Secure (v2.63.0):** During Auto/Force, perform milestone security deltas and a consolidated `PHDK secure` gate after integration and before final Check/delivery, following [PHDK_SECURE.md](PHDK_SECURE.md). Secure is development validation only: it never initiates UAT Prep/UAT/Fix, forbidden local runtime tests, Docker, new infrastructure or paid scans. Remediate authorized vulnerabilities, preserve real security gates, record evidence and residual risk; Critical/High confirmed issues block clearance absent an explicit permitted owner risk decision.

# PHDK

**Optional Data Workspace (v3.1.0):** Plan recommends (without requiring) a per-resource rich tabular grid with sortable headers, composable filters, configurable columns and saved views. Optional inline editing, recovery, import/export and permission-governed custom fields require explicit owner selection. Auto Force never silently enables it. [Standard](PHDK_FLEXIBLE_DATA_WORKSPACE_STANDARD.md). Catalog maturity: **SPECIFICATION_ONLY**, not downloadable code; existing CRUD and eligible import/export remain independent.

**Vendor integrity (v3.0.2):** Plain `PHDK upgrade` preserves customized PHDK copies (including committed changes) and updates only proven historical canonical blobs. `PHDK upgrade force` restores every manifest-owned PHDK file from one pinned commit, including the handoff and interview prompts. Unknown extras and owner rules outside managed blocks are protected. [Upgrade](PHDK_UPGRADE.md) and [Coherence](PHDK_COHERENCE_STANDARD.md).


**Node.js 26 LTS baseline (v3.2.0):** New Node.js projects default to the newest patched **Node.js 26.x Active LTS (Lithium)**, supported until April 2029. Documented Node 24/22 Maintenance LTS exceptions require demonstrated incompatibility and an ADR. Existing Node projects receive a scoped Node 26 migration recommendation and rollback plan, **not an automatic major upgrade**; keep supported majors patched and prioritize Node 20/EOL migration. Reconcile `engines`, version files, lockfiles, build images and observed deployed versions. See [technical stack](technical_stack.md), [Plan](PHDK_PLAN.md) and [Secure](PHDK_SECURE.md).

**UAT is explicit-only (v2.62.0):** `PHDK auto` and `PHDK auto force` finish development, milestone releases, applicable non-UAT Check and delivery without running UAT Prep/UAT/Fix. They retain acceptance stories and offer `PHDK uat` only after delivery; only a fresh explicit `PHDK uat` invocation may begin acceptance and required preparation. `PHDK uat prep` alone does not initiate acceptance. The development lifecycle and optional acceptance path are shown separately below.

**Hook decisions (clarified in v2.65.2):** The [hook decision procedure](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) must load before executing, blocking or asking about ambiguous build/packaging/hook commands. Distinguish static tooling from compiled-application load checks; repair only proven PHDK-owned steps within authorized scope, preserve independent controls, and propose the concrete remaining decision without requesting prohibited local-runtime exceptions.


**Project Handoff to Development Kit**\
**Version v5.2.0**

**Maintainer proposal (not active policy):** [Knowledge-Preserving Adaptive Framework — technical revision brief v2.0](docs/briefs/phdk-adaptive-execution.v2.md) ([document index](docs/INDEX.md)). Publication does not authorize implementation or change downstream standards.

**v3 self-hosting:** PHDK now checks its own 600-line Python limit before distribution. The static coherence checker is modular, with three manifest-vendored scripts and canonical/installed-layout regression fixtures; no downstream Git hook exemption is required. See [the release audit](docs/audits/phdk-v3.0.0-coherence-2026-11-07.md). The separate private PHDK-Modules repository currently has an **empty module catalog**, so it is not yet a source of installable, tested modules.

**Upgrade Force reliability (v2.92.1):** [Upgrade](PHDK_UPGRADE.md) now pins one upstream SHA and verifies published Git blobs through safe attribute-aware clean conversion, instead of comparing Windows CRLF checkout bytes with LF blobs. [Closeout](PHDK_GIT_WORKSPACE_CLOSEOUT.md) preflights ignored data and long paths, detects partial removals and optionally backs up only verified managed main edits. Auto refuses premature completion with pending obligations; the [installed tool locator](scripts/phdk_security_tool_discovery.py) searches existing paths without executing or installing tools. UAT remains opt-in.



**Post-UAT Export Modules (v2.91.0):** Auto/Force collects reuse observations in its existing retrospective without scanning each milestone or initiating UAT. After a *separate explicit* `PHDK uat` reaches `ACCEPTED` on the final deployed revision (following authorized verified `PHDK uat fix` if needed), UAT closeout runs one **read-only** local [Export Modules review](PHDK_POST_UAT_EXPORT_STANDARD.md) and shows a batch of candidates. Absent, failed, incomplete or stale UAT defers discovery. No code moves to private PHDK-Modules or public PHDK without named owner selection, verified rights and separate authorized contribution. The review is not a product-delivery/UAT completion gate.

**Learning closeout and risk-based assurance (v2.78.0):** Every Auto/Force run closes with a bounded, evidence-based retrospective under [PHDK_RETROSPECTIVE_STANDARD.md](PHDK_RETROSPECTIVE_STANDARD.md): what shipped, what was learned, generalizable PHDK proposals and project-local actions. Prepare it with the final authorized change; report actual publication evidence afterward. Zero findings is valid; recommendations add no approval gate, automatic canonical edits, extra agents or report-only release loop. [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) adds conditional domain invariants, characterization/equivalence plans, material-decision provenance and operational recovery for changes risking integrity, value, access or continuity, not just legacy migrations. Technical delivery, acceptance, cutover authorization and executed cutover remain distinct. Local behavioral testing and automatic UAT remain prohibited; downstream adoption is separate. Source-only guards: [scripts/phdk_learning_risk_check.py](scripts/phdk_learning_risk_check.py).

**Browser-assisted provider configuration (v2.76.0):** [PHDK_BROWSER_CONFIGURATION_STANDARD.md](PHDK_BROWSER_CONFIGURATION_STANDARD.md) introduces `PHDK browser on` (alias `PHDK browser allow`) and `PHDK browser off` for task/conversation-scoped external account, OAuth, domain and service-console setup. An explicit owner request to configure necessary project accounts/integrations also enables scoped browser assistance for that task without a redundant command. This does **not** authorize opening the running product to test its UI, journeys or behavior (still explicit `PHDK uat`), unauthorized settings/security/billing changes, secret handling or unattended browsing. Actual browser access and third-party authority must be verified separately; provider saved-state readback is configuration evidence, not product acceptance.

**Human-effort visibility (v2.75.0):** Auto/Force displays a baseline estimate in **focused human workdays** after PMO milestones, before implementation; evidence-based remaining workdays and a progress bar update after verified milestone/slice delivery. This is not AI completion time, a timer, a calendar promise or an approval wait. See [PHDK_EFFORT_ESTIMATION_STANDARD.md](PHDK_EFFORT_ESTIMATION_STANDARD.md), and the optional read-only `scripts/phdk_effort_status.py`.

**Project documentation governance (v2.73.0):** [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md) standardizes `docs/intents/`, `docs/briefs/`, `docs/decisions/`, `docs/plans/`, `docs/images/` and `docs/evidence/`. New durable records have per-document `kebab-case.vN.md` versions, status/provenance metadata and a generated `docs/INDEX.md`; images use topic/`vN/` baselines, while root `TASK.md` remains the live execution record. Capture, Plan, Design, PMO, Auto and Check keep these coherent without bulk-migrating existing projects. The [vendored static auditor](scripts/phdk_docs_audit.py) is read-only by default; only an authorized write task may refresh the index.


**Historical and continuous LOCAL Git cleanup (v3.0.1):** On the first explicitly initiated local Auto/Force run after adoption, inventory historical local branches/worktrees, check fresh GitHub PR evidence and retire only safely verified merged **local** refs. Every subsequent verified milestone also closes its clean local branch/worktree. **PHDK preserves remote GitHub branches**, even when already merged: remote reads are diagnostic only, and a named owner-authorized deletion is a separate task. No remote ref deletion, provider-setting changes, broad pruning, redundant main push or forced worktree deletion. See [cleanup policy](PHDK_GIT_WORKSPACE_CLOSEOUT.md) and [history helper](scripts/phdk_git_history_cleanup.py).

**Git workspace closeout (v2.70.0):** After each verified merged milestone, [PHDK_GIT_WORKSPACE_CLOSEOUT.md](PHDK_GIT_WORKSPACE_CLOSEOUT.md) requires local main fast-forward synchronization and safe retirement of only proven-integrated milestone branches/worktrees. GitHub PR merge already updates remote main; no second push is needed. Local-only blockers and remote-only access are reported separately; never discard unmerged changes or unknown ignored data. The vendored [closeout helper](scripts/phdk_git_closeout.py) verifies target SHA equality and refuses unsafe cleanup.

**Forced-upgrade publication (v2.71.1):** Exact `PHDK upgrade force` must publish changed vendored standards to remote `main` through normal branch/PR/merge as its first milestone, verify the remote manifest via [read-only gate](scripts/phdk_upgrade_remote_gate.py) or equivalent GitHub reads, and synchronize clean local `main` and retire only proven-integrated worktrees. Reuse existing same-goal branches; copier CURRENT/UPDATED is not proof of publication. Bare Upgrade/Preflight retain narrower scope; no redundant main push or destructive cleanup.

**Phase transitions:** [Phase-transition reconciliation](MAIN_DELIVERY_STANDARD.md#phase-transition-reconciliation) keeps temporary plan limits from becoming permanent prohibitions. Plan records the verified PHDK baseline and restriction provenance; a later scoped owner authorization reconciles existing task/plan/status and worker context without duplicate approval. Technical access, spending and explicit UAT remain separate controls; updating documents does not resolve an executor denial.

**Historical architecture audit:** [Intelligent development architecture audit](docs/audits/intelligent-development-architecture-2026-10-18.md) publishes the v2.56.0 assessment, estimates and migration/benchmark proposals, with an addendum identifying later policy changes. It is an optional historical report, not a current instruction or proof of performance gains.

**Optional Company Co documents:** [Quality-management importer corpus](https://github.com/tuyoisaza/PHDK/tree/main/docs/fixtures/companyco/iso9001-2025) provides 35 fictional documents covering 17 processes, editable Word and PDF versions, a consolidated dossier, OCR/version variants and expected extraction cases. This Spanish-language 2025 scenario is sample data for an explicitly requested import exercise; it is not a PHDK execution standard, certification claim or automatic UAT trigger. The corpus is available separately from the vendored standards.

PHDK is an operating system for AI-assisted software delivery. It turns a repository, an idea or an unfinished product into a structured process where AI can understand intent, define a visible design, coordinate work, implement, validate, repair and deliver without losing human control.

**New pre-implementation Design:** [`PHDK_DESIGN.md`](PHDK_DESIGN.md) introduces `PHDK design` and applicable lifecycle stage **25-design**, after technical/content Plan and before affected UI implementation. **Auto presents one complete coded design decision board, separately attributable visual/motion choices, a recommended combination and integrated preview for one approve-all or selective-override answer. Auto Force chooses, records rationale and continues without a PHDK design wait.** The [motion interaction contract](PHDK_DESIGN_SYSTEM.md#motion-interaction-contract--purposeful-transitions) defines menus, expand/collapse, overlay and view transitions, focus and reduced motion. References, alternatives, representative previews and the selected style guide are retained in the repository. Agent selection is never reported as owner approval.

**Cheap deployed-version verification (v2.72.0):** [PHDK_DEPLOYMENT_VERSION_STANDARD.md](PHDK_DEPLOYMENT_VERSION_STANDARD.md) requires a public, no-store JSON `GET /health/version` on HTTP apps with an existing production URL. It reports the product version, vendored PHDK version, exact deployed Git SHA and build time. After authorized GitHub→Railway autodeploy, one bounded `curl` verifies the serving revision without opening Railway or the site; no UAT, browser journey, polling, provider write or new infrastructure is implied. Source `main`, app health and deployed revision are separate evidence.

**Production-first verification (v2.58.0):** [PHDK_PRODUCTION_VERIFICATION.md](PHDK_PRODUCTION_VERIFICATION.md) governs all modes: local static checks/builds only; no local behavioral tests, Docker, extra staging/databases or preview servers. Runtime UAT uses the existing versioned production deployment/database, uniquely run-owned synthetic fixtures and verified cleanup. Static design concepts do not create a browser/runtime exception.

**Risk-based multi-tenant security (v2.59.0):** [PHDK_TENANT_RISK_STANDARD.md](PHDK_TENANT_RISK_STANDARD.md) requires consultative exposure/impact assessment before choosing tenant security architecture. Ask unresolved material questions one at a time; baseline isolation and sensitive-data protection remain mandatory. Per-tenant databases, field encryption, managed keys and dedicated infrastructure scale with assessed and owner-approved risk. No infrastructure changes or local behavioral tests are implied.

**Intelligent execution:** [PHDK_INTELLIGENT_EXECUTION.md](PHDK_INTELLIGENT_EXECUTION.md) permits bounded in-session delegation in any host-supported mode, keeps PMO for portfolio governance and loads context progressively by stage/task/specialist. Worker handoffs do not replace primary-agent integration and delivery. After Design, workers consume the relevant selected-baseline slice rather than every rejected concept.

**Milestone delivery:** [PHDK_PROJECT_MANAGEMENT_STANDARD.md](PHDK_PROJECT_MANAGEMENT_STANDARD.md) makes `MILESTONE_PLAN.md` the value roadmap. Each milestone declares the user capability/journey, scope/dependencies, honest working/simulated/not-run evidence, delivery target/authorization and next milestone. Auto/Force integrate internal slices, then verify/version/merge each completed coherent value milestone to verified main before continuing; slices and lifecycle stages do not trigger releases. Implementation, publication, deployment and acceptance are reported separately.

**Optional reusable-capability planning:** [PHDK_REUSE_CATALOG_STANDARD.md](PHDK_REUSE_CATALOG_STANDARD.md) makes Plan compare **REUSE / ADAPT / BUILD** for common capabilities without forcing reuse. The public [catalog](PHDK_REUSE_CATALOG.json) starts with specification-only synthetic starter targets; `SPECIFICATION_ONLY` always has `implementation: null`. Reusable implementations stay in separate versioned packages and require current evidence, license/security review and portability in a second consumer before `ACCEPTED_VERSIONED`.

**Maintaining PHDK itself:** [PHDK_EVOLUTION_STANDARD.md](PHDK_EVOLUTION_STANDARD.md) governs fresh repository context, naming, workspace ownership, SemVer, release coherence and verified publication. Reading this guide does not activate Auto or authorize unattended changes.

**Auto session handoff.** A long goal can span several conversations. Auto and Auto Force close the current session within a four-hour work budget, earlier if context is at risk or the next slice will not fit. Each close shows a 16:9 milestone board, what reached `main`, the deployed revision when verifiable, and the next action. If work remains, paste the supplied prompt into a fresh conversation to resume from the linked repository records. [Session handoff](PHDK_AUTO_CONTINUITY.md) · [Example board](docs/images/session-status/v1/session-status.example.svg) · [Example snapshot](examples/session-status.example.json).

**Continuity and communication:** [PHDK_AUTO_CONTINUITY.md](PHDK_AUTO_CONTINUITY.md) preserves the scoped mandate through compaction and actual delivery repair/retry. [PHDK_COMMUNICATION_STANDARD.md](PHDK_COMMUNICATION_STANDARD.md) requires concise evidence-based mode/version/progress/git/next-action reporting and avoids repetitive optional promotions. Neither creates background execution.

---

### Start here — `PHDK help`

**Recommended first action after installing PHDK in any repository:** type **`PHDK help`** in the coding-agent conversation. It explains PHDK's purpose, the documented product objective or unknown, **all current commands** and a context-specific next step. It is read-only: it does **not** run Auto, UAT, upgrades or change files. Try `PHDK help auto force` or `PHDK help uat` for detail. See [PHDK_HELP.md](PHDK_HELP.md) and the [canonical command catalog](PHDK_COMMANDS.json). Optional offline printout: `python3 phdk-standards/scripts/phdk_help.py --root .` (canonical checkout: `python3 scripts/phdk_help.py --root .`). `PHDK help` is conversational, not an installed `phdk` shell binary.

# The problem PHDK solves

Software delivery breaks down when requirements live only in chat, agents stop at plans/scaffolds, interfaces are designed only after implementation, parallel work lacks ownership, tests miss product intent, or nobody can show what shipped and what remains blocked.

PHDK makes the work **traceable, repeatable, governable and aligned with the product's actual intent**. Each stage leaves durable evidence, not only a conversational claim.

# Development lifecycle and optional acceptance

For applicable UI work:

```text
PHDK capture
    ↓
PHDK plan — technical stack, architecture and content/navigation structure
    ↓
PHDK design — coded visual/motion choice map, recommended bundle, combined preview and selected guide
    ↓
PHDK PMO / implementation — selected workstreams and real product development
    ↓
Integration Review — coherent candidate and actual owner/host controls
    ↓
SEO → AEO/GEO, when relevant
    ↓
PHDK secure (hybrid gate) → PHDK check → authorized remediation
    ↓
Verified delivery
```

After delivery, only a fresh explicit `PHDK uat` starts the optional acceptance path: necessary UAT Prep → UAT → explicitly authorized UAT Fix/retest. Standalone `PHDK uat prep` prepares identities without starting acceptance.

For a single focused workstream:

```text
Capture → Plan → Design → implementation/integration → applicable SEO/AEO → Check → delivery; optional explicit `PHDK uat` → UAT Prep/UAT/Fix
```

Or run `PHDK auto` for the complete authorized goal. Every invocation revalidates intent/requirements against actual code before reusing prior work, builds missing implementation and completes partial products. UI-independent work can proceed while normal Auto awaits a design choice; dependent UI cannot. Non-visual scopes record Design NOT APPLICABLE rather than inventing screens.

| Stage or mode | Purpose |
|---|---|
| **Capture** | Define intent, users, requirements, constraints and success criteria. |
| **Plan** | Define/reconstruct technical and content architecture plus executable value milestones. |
| **Design** | Select a visible product-specific direction and implementation-ready style guide before affected UI coding. |
| **PMO** | Coordinate confirmed workstreams, dependencies, ownership, workers and integration. |
| **Auto** | Execute the whole authorized lifecycle; ask unresolved Design choices. |
| **Auto Force** | Execute the same lifecycle; decide routine visual choices and remove PHDK-only human-review waits. |
| **Designer Mode** | Implement improvements/redesigns to an existing authorized interface. |
| **UX/UI quality** | Preserve usable journeys, accessible states, consistency and selected-design fidelity. |
| **UAT Prep** | Explicit preparation, standalone or necessary within an explicit UAT request; no automatic Auto stage. |
| **UAT / UAT Fix** | Explicit acceptance of the deployed candidate; repairs/retests require their own command or authorization within active explicit UAT. |
| **SEO / AEO-GEO** | Improve applicable public discoverability and factual answer clarity without invented ranking promises. |
| **CRUD governance** | Enforce justified resource × role × surface operations and authorization evidence. |
| **Secure** | Hybrid milestone security checks and consolidated pre-delivery audit/remediation. |\n| **Check** | Audit applicable standards and produce a scoped remediation backlog. |

# Before every command: PHDK Preflight

[PHDK_PREFLIGHT.md](PHDK_PREFLIGHT.md) verifies installation, canonical versus installed version, manifest/managed instruction integrity, relevant capabilities and actual tool availability. A registry URL is not proof a skill is installed. Use relevant available capabilities unless disabled by the owner; missing optional capabilities do not automatically block work.

When PHDK-owned standards are clean and stale, Preflight conservatively synchronizes from canonical main. It never silently overwrites dirty PHDK files or downstream owner content. Inside Auto, reuse Preflight and refresh only newly relevant capabilities instead of loading every standard at every stage. See [SKILLS_REGISTRY.md](SKILLS_REGISTRY.md).

# Lifecycle deliverables and historical handoffs

Current state is `PHDK_LIFECYCLE_STATUS.md`. Each full run records material stage evidence under:

```text
docs/phdk/lifecycle/<run-id>/
  00-preflight/
  10-capture/
  20-plan/
  25-design/
  30-pmo/
  40-integration/
  45-uat-prep/
  50-uat/
  60-uat-fix/
  65-seo/
  67-aeo-geo/
  70-check/
  80-remediation/
  90-delivery/
```

Each executed/reused stage has `HANDOFF.md` and material snapshots. Later stages validate required inputs and reopen only materially invalidated upstream decisions. Historic completed runs are not rewritten to invent retrospective Design approval. Full contract: [PHDK_LIFECYCLE.md](PHDK_LIFECYCLE.md).

| Stage | Canonical outputs |
|---|---|
| Document paths | For new projects, the logical Capture/Plan names below resolve to indexed `docs/<category>/<name>.vN.md` locations; existing coherent root paths remain valid until an authorized migration. |
| Preflight | `PHDK_PREFLIGHT_REPORT.md` |
| Capture | `PROJECT_INTENT.md`, `PROJECT_BRIEF.md`, `PRD.md`, `FEATURES.md`, `REQUIREMENTS_TRACEABILITY.md` |
| Plan | Solution/repository/UX architecture, UX baseline/journeys, draft `UI_DESIGN_SYSTEM.md` / `UX_UI_DECISIONS.md`, `MILESTONE_PLAN.md`, `IMPLEMENTATION_PLAN.md`, ADRs and TASK integration |
| Design | Refined **same** design-system/decisions files, actual assets in `docs/design/`, mode-correct decision provenance and affected plan/task updates |
| PMO | `PMO.md`, `PMO_WORKSTREAMS.md`, `PMO_DEPENDENCIES.md`, `PMO_STATUS.md` |
| Integration | `INTEGRATION_REPORT.md` |
| UAT Prep | `UAT_AUTH_PLAN.md`, `UAT_ROLE_MATRIX.md`, `UAT_FIXTURE_MANIFEST.md`, `UAT_PREP_REPORT.md` |
| UAT | `UAT_CASES.md`, `UAT_REPORT.md`, applicable `UX_UI_AUDIT_REPORT.md` |
| UAT Fix | `UAT_REMEDIATION.md`, retest/updated acceptance evidence and applicable UX/UI remediation |
| SEO | `SEO_AUDIT_REPORT.md`, `SEO_CHECKLIST.md`, `SEO_REMEDIATION_REPORT.md` or justified N/A |
| AEO/GEO | `AEO_GEO_AUDIT_REPORT.md`, `AEO_GEO_CHECKLIST.md`, `AEO_GEO_REMEDIATION_REPORT.md` or justified N/A |
| Check / remediation | `PHDK_CHECK_REPORT.md`, `PHDK_REMEDIATION_REPORT.md` when applicable |
| Delivery | `DELIVERY_REPORT.md` and completion/remote-target evidence |

# Core commands

Start with **`PHDK help`** for the complete current command list and an evidenced project-specific recommendation. The sections below detail major workflows; [the catalog](PHDK_COMMANDS.json) covers all documented commands and aliases.

## Private PHDK Modules library

PHDK keeps public standards and a sanitized reuse catalog; the separate **private PHDK-Modules library** holds approved generic code. Modules have stable categorized IDs and independently versioned, immutable release snapshots with SHA-256 history and no silent overwrite. The receiving command is **private-local** (`propose` → explicit selection/rights/security gate → `receive` → `verify` → scoped private PR), not an automatic transfer triggered by `PHDK export modules`. No private source, coordinates, customer data or pending library inventory goes into public PHDK; no project auto-upgrade. **Remote availability must be verified; preparing a starter does not create a private GitHub repository.** See [PHDK_MODULE_LIBRARY_STANDARD.md](PHDK_MODULE_LIBRARY_STANDARD.md).

## `PHDK export modules`

From an already authorized donor project, inspect local source-folder metadata and the installed reuse catalog with `python3 phdk-standards/scripts/phdk_export_modules.py --root .` (add `--json` for a structured private report). Present a batched NEW/EXTEND/STANDARD/LOCAL_ONLY recommendation with actual evidence, rights/security/portability gaps and owner choice. **Scanning never copies code or publishes to PHDK.** After specifically authorized extraction, publish generic contracts/catalog data to PHDK by PR and reusable implementation to separately versioned package repositories, not the PHDK standards repo. No automatic UAT, cross-repository access, consumer upgrades or background jobs. See [PHDK_EXPORT_MODULES.md](PHDK_EXPORT_MODULES.md).


## `PHDK capture`

Turn an idea or existing repository into a professional product baseline. Capture investigates docs, code/routes, domain models/APIs, tests, configuration, intents, ADRs, current task/status and relevant history before asking what remains unknown.

It separates stated intent, implemented behavior, inferred requirements, legacy/accidental behavior and open decisions. It creates the five Capture artifacts listed above, explicitly says whether material questions remain, and identifies the stored results for review. Capture alone does not implement the product.

## `PHDK plan`

Turn requirements into architecture and executable delivery work.

- **Greenfield:** define a target architecture appropriate to the requirements.
- **Brownfield:** reconstruct current architecture, preserve sound decisions and define incremental convergence; do not reset a working project to defaults.

Plan covers solution/repository topology, web/API boundaries, data ownership, integrations, auth/security, applicable AI, observability/verification, conceptual UX/content architecture and dependency ordering. It produces:

```text
SOLUTION_ARCHITECTURE.md
REPOSITORY_ARCHITECTURE.md
UX_ARCHITECTURE.md
MILESTONE_PLAN.md
IMPLEMENTATION_PLAN.md
ARCHITECTURE_DECISIONS.md   # when applicable
TASK.md
```

UI projects also retain the UX baseline/journeys and draft design-system constraints. **Plan does not pretend final visual choices are approved: it hands those inputs to Design.** Design later adjusts only affected tasks and decisions. See [PHDK_PLAN.md](PHDK_PLAN.md).

Value milestones map requirements, workstreams, dependencies, risks, acceptance evidence and expected SemVer impact. In Auto/Force, a completed value milestone is technically verified within permitted scope, versioned, committed with the version prefix, merged through the normal PR route and remotely verified; execution then continues from main. Final UAT maps milestones to user stories and cases.

## `PHDK design`

Define how the product should look and feel **before implementing its interface**.

```text
PHDK design
```

The stage consumes the planned tech stack, content/navigation structure, audience, primary tasks and existing brand decisions. It recovers references already provided and offers visual examples/recommendations when the owner has none. It does not assign reference-hunting homework or ask for information already known.

Four guided decision groups:

| Decision | What PHDK presents |
|---|---|
| **Identity** | Product-appropriate visual directions, typography and image/icon language. |
| **Composition** | Navigation, hierarchy, layout and density using comparable content. |
| **Graphic system** | Semantic palettes, type/spacing scale, shared components and relevant states. |
| **Experience** | Representative screens and the critical flow, including responsive composition and feedback. |

Default to four meaningful alternatives where useful, not four mandatory aesthetic labels for every product. Constrained brands may need fewer. Present one unresolved question at a time with a recommendation and tradeoffs; the owner can combine or reject options.

| Invocation | Who chooses? |
|---|---|
| Standalone `PHDK design` | The owner, through guided questions and selected-preview approval. |
| `PHDK auto` | The owner. Auto waits for the unresolved visual answer before dependent UI coding. |
| `PHDK auto force` | The agent. It chooses, records `AGENT_SELECTED_AUTO_FORCE` and continues without a PHDK visual-approval wait. |

Actual explicit owner restrictions, security and spending boundaries remain in all modes. FORCE never fabricates owner approval. Existing valid owner-approved baselines are reused instead of repeating the interview. Switching from Auto to Force resolves a PHDK-only design wait by making the choice, not skipping the design work.

Preview coverage is proportional: typically entry, primary task/data-heavy screen and settings/admin **only where applicable**, with a narrow/mobile composition, critical states and a short flow storyboard. Comparison boards default to **16:9 HD (1920×1080 or higher equivalent)**; mobile layouts are shown inside them without distortion. A one-page site does not acquire a fake dashboard to satisfy the template.

The durable package reuses existing truth documents:

```text
UI_DESIGN_SYSTEM.md       # selected visual style guide and implementation mappings
UX_UI_DECISIONS.md        # references, alternatives, choices, rationale and provenance
docs/design/
  references/            # metadata and permitted retained assets
  concepts/
  previews/              # selected artifacts and editable sources where available
docs/phdk/lifecycle/<run-id>/25-design/HANDOFF.md
```

The style guide maps to the **single canonical shared token/component source**, including light/dark/corporate semantics. It does not introduce a second palette or per-page hardcoded colors. Selected assets must be retained or immutably referenced, not only linked to a mutable external preview.

Static design concepts are not browser testing or proof the application works. Unrendered HTML/SVG is not a shown preview. When visual tooling is unavailable, Auto discloses the limitation and needs an informed `OWNER_ACCEPTED_SPEC_ONLY` choice; FORCE selects from available evidence, records visual evidence UNVERIFIED and continues permitted work. No local server, Docker, extra environment, paid workaround or new browser exception is required.

UAT later compares the actual deployed UI to the selected baseline; Check evaluates provenance, real artifacts, component/token usage and current evidence. Material design changes reopen only affected choices; routine fidelity repairs do not restart the interview. Full contract: [PHDK_DESIGN.md](PHDK_DESIGN.md).

## `PHDK designer mode`

This separate explicit mode inspects an existing interface, chooses a product-specific direction, **implements** improvements and performs permitted static checks. Rendered acceptance requires a separate explicit `PHDK uat`. It is not completed by delivering only a style guide or attractive screenshot.

Use [PHDK_DESIGNER_MODE.md](PHDK_DESIGNER_MODE.md) and actual design-system readiness. Preserve valid selected Design decisions, functionality, permissions, diagnostic controls and brand. Parent Auto/Force mode controls material new visual choices when present; standalone Designer retains its explicit autonomous redesign scope.

## `PHDK PMO`

Coordinate multiple active fronts. PMO reads requirements, plans, code, branches/PRs and acceptance/audit evidence, then presents a candidate portfolio for one confirmation/add/remove/reprioritize decision.

It manages dependencies, ownership, shared files/collision risks, workstream status, branches/worktrees, integration readiness and blockers. Its four canonical artifacts are in the deliverables table. Dependent UI work consumes the selected Design baseline; independent work may continue during an ordinary Auto design wait.

Any host-supported PHDK mode may delegate bounded in-session tasks under `PHDK_INTELLIGENT_EXECUTION.md`. PMO governs portfolio workstreams. Workers receive one confirmed scope, use bounded Auto semantics, cannot recursively delegate/select new work and cannot finalize shared global integration independently. The primary orchestrator owns the combined result. Without worker support, coordinate sequentially and say so.

## `PHDK auto`

Execute one complete authorized goal. **Auto now includes stack maintenance by default:** every new Auto/Force run performs a fresh Stack Security Review at Preflight and automatically applies compatible repository-owned security maintenance such as supported same-major Node.js security patches and compatible dependency security fixes. No separate `PHDK upgrade force` or remediation sentence is required. Major migrations, provider/infrastructure changes, spending, secret/account operations and explicit owner exclusions remain separate boundaries.


```text
PHDK auto
```

Auto rereads intent and requirements against actual code every invocation, reuses only current/coherent artifacts, builds absent code and completes partial implementation without discarding valid work. A scaffold or documentation is not a completed app; unavailable repository access remains UNVERIFIED.

**Plan → Design → implementation is one active goal.** Auto asks unresolved visual choices and waits for your answer; after the applicable Design decision, it continues without another development command or ceremonial approval. It does not silently reduce complete scope to an MVP. A design wait blocks dependent UI, not genuinely independent authorized tasks.

The Auto sequence includes Capture, Plan, Design, PMO/implementation, Integration, applicable SEO/AEO, Check/remediation and delivery. UAT Prep/UAT/Fix are separate optional stages triggered only by explicit `PHDK uat`. A status board shows development progress and marks UAT Prep/UAT/UAT Fix DEFERRED — OWNER OPT-IN, with UAT NOT RUN separate from completion. Generic Auto with several coherent active fronts uses PMO portfolio confirmation instead of forcing one arbitrary task.

## `PHDK auto force`

Use the same lifecycle with autonomous routine visual decisions and no PHDK-only human-review stops:

```text
PHDK auto force
```

FORCE still explores and records Design; it does not wait for style selection or final visual approval. It records agent selection and rationale, never a fictional owner sign-off. PHDK-only review gates are `NON_BLOCKING_BY_MODE` from entry without preventive reviewer/protection investigations. Actual owner/host/security restrictions remain.

FORCE reviews source/diff, performs permitted checks, pushes the scoped branch, opens/updates the PR, merges and reads back main. Actual hook/tool/GitHub failures trigger report → diagnosis → scoped repair → revalidation → retry; unchanged rejected writes, force-pushes, disabled hooks, alternate credentials/transports and provider-setting evasion are prohibited.

Both variants retain mandate provenance, scope/target/restrictions, progress and next action in `docs/phdk/lifecycle/<run-id>/AUTO_STATE.json`. The file is factual context, not cross-session authority. The advisor distinguishes `design_choice`: normal Auto waits with `DESIGN_AWAITING_OWNER`; FORCE returns a selection action before dependent UI. Independent tasks keep moving. Missing/malformed state is repaired internally. See [PHDK_AUTO_CONTINUITY.md](PHDK_AUTO_CONTINUITY.md) and [scripts/phdk_auto_gate.py](scripts/phdk_auto_gate.py).

Updating, installing or discussing PHDK never activates Auto. Neither mode executes in the background or continues after the active conversation ends.

## `PHDK uat prep`

Explicit `PHDK uat prep`, or necessary Prep within an explicitly initiated `PHDK uat`, follows [PHDK_UAT_PREP.md](PHDK_UAT_PREP.md) to implement missing safe Company Co synthetic identities, repeatable seeders, legitimate role sessions, authorized Test as, fixture ownership and cleanup. Apply the [synthetic identity standard](UAT_SYNTHETIC_IDENTITY_STANDARD.md) and its [Company Co roster](COMPANY_CO_UAT_IDENTITIES.json). Prep provisions one identity for each applicable role in each tested tenant, with memberships and assignable records. During UAT, authenticate the elevated actor once and use audited Test as for business journeys. Single-tenant apps use their own admin. Direct-login cases have distinct evidence. For a verified synthetic deployment before launch, [pre-live JWT testing](JWT_STANDARD.md#pre-live-synthetic-mfa-and-jwt-testing) allows a provider-native test factor or an expiring exception limited to named fixtures. The report states whether a second factor was exercised.

The production-first verification policy governs actual runtime checks. Prep does not grant browser access, authentication bypasses, human password/bearer collection, provider writes, local tests or new environments. If it changes code, reconcile/deliver the new candidate before acceptance. Stage 50 separately verifies browser availability.

## `PHDK uat`

Only a fresh explicit owner invocation starts acceptance and its necessary Prep. Auto/Force completion, deployment, Check and prior UAT failures do not start it. Acceptance follows:

```text
Project intent → user story → requirement/acceptance criterion → UAT case → evidence
```

Create `UAT_CASES.md` and `UAT_REPORT.md`. Follow the [defect workflow](UAT_DEFECT_WORKFLOW.md) to log each finding as it appears, continue independent tests on the same build and report open versus verified fixes. A single explicit request can authorize the initial pass followed by repair and retest. For tabular CRUD, use the [data exchange standard](TABULAR_DATA_EXCHANGE_STANDARD.md): UAT downloads and fills the template, generates its own valid and invalid input files, and verifies the populated export against persisted records. For each UI journey, verify what the role can understand before acting, how it finds the next step, and how it recognizes completion. Compare the rendered candidate with the selected Design baseline. Record the functional and workflow UX results with evidence. Apply the [workflow acceptance decision](UAT_STANDARD.md#workflow-acceptance-decision) to conclude ACCEPTED, NOT ACCEPTED or ACCEPTANCE INCOMPLETE.

Read [JWT_STANDARD.md](JWT_STANDARD.md), [UAT_JOURNEY_STANDARD.md](UAT_JOURNEY_STANDARD.md) and [USE_COMPANY_CO_INFO_FOR_DEMOS.md](USE_COMPANY_CO_INFO_FOR_DEMOS.md) when authenticated journeys/fixtures apply. Use legitimate role-specific sessions, safe synthetic records, negative tenant/role boundaries and auditable elevated switching. JWT is conditional on actual application authentication, not mandatory for OAuth/cookie apps. Never request secrets in chat or fabricate privileged access. No automatic bulk email to `@tujuisasa.com`.

[UAT_BROWSER_READINESS_STANDARD.md](UAT_BROWSER_READINESS_STANDARD.md) separately verifies phase permission and actual connected browser, with no invented paid workaround. Keep unavailable cases blocked and independent cases moving. Revoke sessions and verify synthetic cleanup on success, failure or interruption.

## `PHDK uat fix`

Explicit `PHDK uat fix`, or repair authorization within an active explicitly initiated UAT, turns unresolved acceptance into defects and an executable repair plan. For each FAIL/BLOCKED/MANUAL case, identify cause, impact, actor, location, ordered action, closure evidence and retest command. Repair in-scope source/auth/fixture gaps and rerun only permitted deployed cases. Do not create local/in-process harness execution contrary to the governing policy.

Real external account, provider, secret, host-control or browser limitations get exact owner actions rather than a bare BLOCKED label. Material design direction changes follow the current mode's affected-choice policy; fidelity fixes do not require a fresh full interview.

## SEO and AEO/GEO — after Integration, before Check

[PHDK_SEO.md](PHDK_SEO.md) audits and applies safe public-site corrections; [PHDK_AEO_GEO.md](PHDK_AEO_GEO.md) improves factual answers, entity clarity and source credibility. Both retain reports/handoffs and permitted static verification evidence. Auto does not require UAT reports or runtime regressions; a later explicit UAT validates affected behavior. Private-only scope records justified N/A. Neither grants extra production/browser/provider access or promises rankings/AI citations.

## `PHDK check`

Audit applicability and actual implementation/evidence. Findings include COMPLIANT, GAP, PARTIAL, NOT APPLICABLE, UNKNOWN / DECISION NEEDED and UNVERIFIED. Remediation is AUTO-FIXABLE, FIXABLE WITH VALIDATION, DECISION REQUIRED or EXTERNAL / MANUAL.

The first bare Check is read-only except its report, followed by one question about executing enumerated fixable gaps. A yes authorizes that backlog only. `PHDK check --fix` explicitly includes safe in-scope remediation; active Auto also repairs its applicable authorized gaps. Sensitive tenancy/permissions, live destructive effects and external credentials are not silently authorized.

For UI scope, inspect Design provenance, retained previews or disclosed limitations, stage25 handoff, shared tokens/components and actual fidelity evidence. A valid FORCE agent choice is not missing owner approval; a file's mere existence is not compliance.

# Cross-cutting product standards

## Universal administration console

[ADMIN_CONSOLE_STANDARD.md](ADMIN_CONSOLE_STANDARD.md) requires real protected Configuración / Settings for applicable administered portals. Establish single tenant (elevated admin) versus multi-tenant (platform super_admin plus tenant admins), without silent migration. Implement actual users/invitations/roles/permissions, applicable tenant lifecycle, locale, safe debug/integrations/secret status, backups/audit/security/observability, templates and auditable role testing. Require UI + API + persistence + negative-permission evidence, not placeholder tabs.

For AI products, Prompts describes agent purpose, callsite, approved DB/API inputs, versioned prompts, JSON output schema and destination/next-agent workflow graph. Applicable roles and security boundaries remain server-enforced.

## Automation and cost hygiene

[PHDK_AUTOMATION_HYGIENE.md](PHDK_AUTOMATION_HYGIENE.md) applies to every Check: identify leftover PHDK Actions, agents, schedules, watcher/reload loops, cron/restart storms and CI waits. Compare source with read-only GitHub/Railway state, preserve valid checks/autodeploy and label unavailable remote evidence UNVERIFIED. The vendored static collector cannot prove workflows inactive; provider reconfiguration is not an automatic fix.

## Canonical design system and themes

[PHDK_DESIGN_SYSTEM.md](PHDK_DESIGN_SYSTEM.md) defines applicable shared shadcn-compatible/Radix components, Tailwind semantic tokens, Motion, Lucide and en/es/pt conventions. Preserve project exceptions and actual installed compatibility. Designer Mode checks readiness before implementation; greenfield Design may specify compatible planned dependencies without claiming installation.

[PHDK_THEME_STANDARD.md](PHDK_THEME_STANDARD.md) requires one canonical light/dark/corporate semantic palette source and no hardcoded per-screen colors. The applicable platform administrator edits persisted presets in Configuración → Edición de templates, with corporate visibility/fallback controls and server-side permissions. [scripts/phdk_theme_audit.py](scripts/phdk_theme_audit.py) gives static signals, not runtime persistence/propagation/accessibility proof.

## Verified completion

[PHDK_COMPLETION_GATE.md](PHDK_COMPLETION_GATE.md) requires remote SHA/version and honest machine-readable evidence after main delivery. PR state, scope and commitments remain independently audited. Open PRs or locally generated files are not published completion.

# Standards activate only when relevant

Intent and requirements determine applicability. Do not add RBAC to a role-free product, AI infrastructure without AI, migrations without schema changes, PMO overhead for one simple task or a Design interview for non-visual scope. A standard's existence is not authorization for new features.

# AI-native project support

Actual AI integrations require centralized provider access (`packages/ai` or equivalent), configurable provider/model, prompt-injection defenses, structured output validation, token/cost observability and attribution, rate/cost safeguards, timeouts/retry limits and kill switches.

Applicable privileged administration includes Prompts with an agent/prompt list, editable Name, Personality prompt, Execution prompt and Output JSON schema, stable identity, revisions and audit history. Consumption evidence attributes provider/model, feature/workflow, agent/prompt revision, tokens/cost, latency and errors. Projects without AI do not receive these requirements. No unapproved paid verification follows from these standards.

# Human control and safety boundaries

Autonomy operates inside explicit human direction. Owners define intent, portfolio, material product/security choices, actual formal approvals and external actions. Normal Auto asks visual choices; FORCE delegates those routine choices to the agent without fabricating owner approval. Real retained owner restrictions, security/access controls, hooks and spending boundaries remain effective.

No unattended/overnight execution, recurring agents, Actions/hosted CI activation, local runtime tests, Docker, preview servers/new staging/databases, secret inspection, real-data test mutations or **unapproved** provider administration. Browser/headless **product** verification is only scoped UAT/UAT Fix on the existing permitted deployment; separately owner-authorized provider-console setup follows the external configuration standard. Static design artifact creation is distinct, and never proves behavior. See [EXECUTION_SCOPE.md](EXECUTION_SCOPE.md) and [PHDK_PRODUCTION_VERIFICATION.md](PHDK_PRODUCTION_VERIFICATION.md).

## Stack review on upgrade

The [current threat intelligence and agent trust review](PHDK_SECURE.md#current-threat-intelligence-and-agent-trust-review) is part of each triggered security review: recent primary-source campaigns, evidence-bounded agent/CI/repository/host checks, safe pre-execution inspection, and scoped mitigation. No new background scanner, provider changes or automatic product rollout.

Every `PHDK upgrade` / `PHDK upgrade force` includes the bounded read-only [Stack Security Review](PHDK_SECURE.md#stack-security-review), even when standards are already current. Preflight runs it once when adopting a new version. It checks runtimes, resolved dependencies/frameworks, images and data engines against current official advisories/support schedules, separating source, build and deployed evidence.

Report **STANDARDS_SYNC**, **STACK_REVIEW_COVERAGE** and **STACK_SECURITY_STATUS** independently. Vendoring can succeed with security findings or unverified runtime evidence; it does not patch the application. Existing supported Node majors receive patch recommendations first; EOL/major migrations require compatibility work. Reuse current evidence at unchanged stages; no scheduler, new infrastructure, package installation or UAT is introduced.

## Central downstream repository status

[PHDK_REPOSITORY_STATUS.md](PHDK_REPOSITORY_STATUS.md) defines a lightweight registry for PHDK repositories owned by `tuyoisaza`. When a foreground PHDK session is operating on `tuyoisaza/<repo>` and already has write access to canonical `tuyoisaza/PHDK`, it refreshes:

```text
docs/repos/<repo>/status.md
```

The snapshot records the downstream PHDK version, observed repository SHA, evidence-backed runtime/framework/package-manager/data-engine/image versions and the independent Stack Security Review result. This lets maintainers identify repositories behind the current PHDK release or current stack-security recommendations. Missing canonical write access is reported without blocking the downstream task or requesting credentials. No background agent, crawler, Action, webhook or scheduler is introduced.

# Keep PHDK synchronized

```text
PHDK upgrade
```

Conservatively synchronizes standards, preserving dirty PHDK files and reporting conflicts, then reviews the actual project stack even when no standards changed.

```text
PHDK upgrade force
```

Performs the forced PHDK-owned standards synchronization, Stack Security Review and verified remote-main publication. **Then it stops and asks whether to launch `PHDK auto force` (Sí/No)**, showing the repository and proposed scope. An explicit "Sí" starts Auto Force in the current session, without another typed command; "No" or silence stops after the upgrade. If approved, Auto Force continues the existing authorized goal or bounded repository maintenance, with the normal UAT/provider/spending/security restrictions. The upgrade itself never runs product changes.

# Other operational commands

`PHDK unlock` reconciles documentary blockers while preserving actual protections, access, security and controls. `PHDK Developer Mode` is a separate explicitly activated, temporary direct-main exception for eligible small low-risk tasks. Neither silently starts another mission.

# How to start

**Right after installing or upgrading PHDK, run `PHDK help` in the agent conversation.** Its recommendation is informational and never executes itself.

For explicit stages on a UI project:

```text
PHDK capture
PHDK plan
PHDK design
PHDK PMO
```

Then implement and continue applicable acceptance/audit/delivery. Or use `PHDK auto` for the complete goal with guided visual choices; use `PHDK auto force` to let the agent choose and continue.

The lifecycle board includes Preflight, Capture, Plan, **Design**, PMO/Workstreams, Integration, UAT Prep/UAT/Fix, SEO/AEO, Check/Remediation and Delivery. Development statuses are PENDING, RUNNING, REUSED, COMPLETED, BLOCKED and NOT APPLICABLE. In Auto, UAT Prep/UAT/UAT Fix instead remain DEFERRED — OWNER OPT-IN, with UAT NOT RUN; their absence does not block delivery. A normal Auto design wait is explicitly `DESIGN_AWAITING_OWNER`; answering resumes the active goal.

For an existing project, use `PHDK upgrade`, then Capture/Plan to reconstruct intent and architecture. Design reuses valid choices and changes only affected scope; no automatic wholesale redesign. `PHDK auto` performs this reconciliation within an authorized complete goal. For unclear standards drift, use `PHDK check` first.

# The PHDK philosophy

**Portfolio-first operating policy (v2.74.0).** PHDK is an opinionated, owner-governed engineering system for a portfolio of related software products, not a generic agent methodology. Turn human intent into verified user value while making proven knowledge and capabilities compound across projects.

- **Intent and user value:** deliver usable outcomes rather than accumulating plans, scaffolds, documentation or agent activity.
- **Reuse-first, not reuse-forced:** consider compatible existing components and the reusable catalog before rebuilding common functions; choose REUSE, ADAPT or BUILD based on fit, cost, security, license and evidence. A specification is not an implemented package.
- **Defined, evolvable stack:** `technical_stack.md` is the shared baseline so modules and best practices transfer. Version and review material changes; respect sound existing brownfield architecture and project ADRs.
- **Lightweight local, cloud-first:** editing, static/diff review, lint, typechecks, compilation and safe builds are allowed locally; no Docker, local application/database services or local behavioral/runtime test execution. Deliver through existing GitHub-connected production (Railway where already configured); confirm the deployed revision independently and reserve runtime UAT for explicit owner authorization.
- **Accountability and collective learning:** keep traceable intent, decisions and evidence; load only task-relevant instructions; treat real production signals and project discoveries as proposed future work, not authorization to alter another repository or disclose private donor code.

Operational standards: [reuse](PHDK_REUSE_CATALOG_STANDARD.md), [stack](technical_stack.md), [production verification](PHDK_PRODUCTION_VERIFICATION.md), [scope](EXECUTION_SCOPE.md) and [progressive context](PHDK_INTELLIGENT_EXECUTION.md).

Intent before implementation; visible design before dependent UI coding; requirements and decisions that survive chat sessions; complete authorized work rather than ceremonial continuation prompts; parallel ownership/integration discipline; acceptance tied to user needs; actionable blockers; proportionate standards; autonomy with accountability; evidence for every completion claim; and a repository that preserves the project's durable memory.

# Documentation map

**Product documents:** [Documentation hierarchy, nomenclature and traceability](PHDK_DOCUMENTATION_STANDARD.md) applies to newly created/materially revised *downstream project* artifacts. Existing root `PROJECT_INTENT.md`, `MILESTONE_PLAN.md`, `UI_DESIGN_SYSTEM.md` and other legacy paths listed below are logical names and remain compatible inputs. New versioned records live in appropriate `docs/` categories and are located via `docs/INDEX.md`. This does not rename PHDK's own uppercase standard files or require empty directories.


| Need | Read |
|---|---|
| Maintainer sessions/evolution | [PHDK_EVOLUTION_STANDARD.md](PHDK_EVOLUTION_STANDARD.md) |
| Auto learning and canonical improvement proposals | [PHDK_RETROSPECTIVE_STANDARD.md](PHDK_RETROSPECTIVE_STANDARD.md) |
| Critical-change invariants, equivalence and cutover | [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) |
| Product document naming, history, index and audit | [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md), [scripts/phdk_docs_audit.py](scripts/phdk_docs_audit.py) |
| Execution boundaries | [EXECUTION_SCOPE.md](EXECUTION_SCOPE.md) |
| Production-first verification | [PHDK_PRODUCTION_VERIFICATION.md](PHDK_PRODUCTION_VERIFICATION.md) |
| Preflight | [PHDK_PREFLIGHT.md](PHDK_PREFLIGHT.md) |
| Lifecycle/historical handoffs | [PHDK_LIFECYCLE.md](PHDK_LIFECYCLE.md) |
| Capabilities/progressive execution | [SKILLS_REGISTRY.md](SKILLS_REGISTRY.md), [PHDK_INTELLIGENT_EXECUTION.md](PHDK_INTELLIGENT_EXECUTION.md) |
| Requirements capture | [PHDK_CAPTURE.md](PHDK_CAPTURE.md) |
| Architecture/planning | [PHDK_PLAN.md](PHDK_PLAN.md) |
| Visual style guide/previews/choices | [PHDK_DESIGN.md](PHDK_DESIGN.md) |
| Existing-interface implementation/redesign | [PHDK_DESIGNER_MODE.md](PHDK_DESIGNER_MODE.md) |
| Milestones | [PHDK_PROJECT_MANAGEMENT_STANDARD.md](PHDK_PROJECT_MANAGEMENT_STANDARD.md) |
| Workstream coordination | [PHDK_PMO.md](PHDK_PMO.md) |
| Whole-goal development | [PHDK_AUTO.md](PHDK_AUTO.md) |
| FORCE, design choice continuity, repair/retry | [PHDK_AUTO_CONTINUITY.md](PHDK_AUTO_CONTINUITY.md) |
| UAT preparation | [PHDK_UAT_PREP.md](PHDK_UAT_PREP.md) |
| UAT/repair | [UAT_STANDARD.md](UAT_STANDARD.md) |
| Compliance | [PHDK_CHECK.md](PHDK_CHECK.md) |
| Main delivery | [MAIN_DELIVERY_STANDARD.md](MAIN_DELIVERY_STANDARD.md) |
| AI administration | [AI_ADMIN_STANDARD.md](AI_ADMIN_STANDARD.md) |
| Testing rules | [TESTING_STANDARD.md](TESTING_STANDARD.md) |
| Cryptography/PQC, key lifecycle and per-hop evidence | [PHDK_CRYPTOGRAPHY_STANDARD.md](PHDK_CRYPTOGRAPHY_STANDARD.md) |
| Security/tenant risk | [DEVSECOPS.md](DEVSECOPS.md), [PHDK_TENANT_RISK_STANDARD.md](PHDK_TENANT_RISK_STANDARD.md) |
| Versioning | [VERSIONING.md](VERSIONING.md) |
| Upgrade | [PHDK_UPGRADE.md](PHDK_UPGRADE.md) |
| Repository status registry | [PHDK_REPOSITORY_STATUS.md](PHDK_REPOSITORY_STATUS.md) |
| Changes/releases | [CHANGE_MANAGEMENT.md](CHANGE_MANAGEMENT.md) |
| Technical release history | [CHANGELOG.md](CHANGELOG.md) |

# Installation

Vendor the exact `PHDK_MANIFEST.txt` mappings under `phdk-standards/` and add the appropriate managed block to the active coding tool's native instructions, preserving owner content.

| Tool | Project-local skill location |
|---|---|
| Claude Code | `.claude/skills/phdk` |
| Cursor | `.cursor/skills/phdk` |
| Codex CLI / Antigravity | `.agents/skills/phdk` |
| Windsurf | `.windsurf/skills/phdk` |
| VS Code / GitHub Copilot | `.github/skills/phdk` |
| OpenCode | `.opencode/skills/phdk` |
| Pi | `.pi/skills/phdk` |

Use the tool actually in use. No background updater, scheduler or CI agent is required.

# Project status

PHDK is actively evolving. This README describes what it is and how to use it, not a substitute for release history. See [CHANGE_MANAGEMENT.md](CHANGE_MANAGEMENT.md) and [CHANGELOG.md](CHANGELOG.md) for release notes and historical changes.
