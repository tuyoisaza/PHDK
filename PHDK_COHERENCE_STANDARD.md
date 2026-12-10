## Cumulative scope and owner choices (v5.1.0)

Ship phdk_continuity_validate.py atomically with the completion checker and Auto advisor. Validate cumulative scope, owner reductions, milestone/goal separation and assessed standard-application choices in canonical and installed layouts. Follow [Auto continuity](PHDK_AUTO_CONTINUITY.md#cumulative-mandate-and-standard-application-choices-v510), [completion proof](PHDK_COMPLETION_GATE.md#cumulative-auto-completion-proof-v510) and [Secure choices](PHDK_SECURE.md#nonautomatic-standard-application-decisions-v510).

## Security coverage and truthful closure (v5.0.0)

Ship the completion checker and both companion validators atomically. Check security coverage routing, rejection of incomplete/contradictory records, source/installed layouts and preservation of optional UAT and scoped authority. Follow [Secure coverage](PHDK_SECURE.md#evidence-bounded-security-completion-v500) and [completion evidence v2](PHDK_COMPLETION_GATE.md#security-coverage-contract-v2).

## Cryptography release coherence (v4.4.0)

Vendor `PHDK_CRYPTOGRAPHY_STANDARD.md`, `schemas/cryptography-inventory.v1.schema.json`, `scripts/phdk_crypto_validate.py` and all four reference files under `examples/cryptography/` exactly once. Reconcile Plan/Auto/Secure/Check/Upgrade/Preflight, technical stack, tenant/DB, testing/UAT, Help and managed agent/skill/native routing. Require actual supported PQC implementation within the authorized scope, separate per-hop and authentication evidence, owned expiring exceptions, no invented runtime protection and no new command or permission. The inventory helper proves consistency only, even with gaps/unknowns. Run focused offline validator/reference tests plus canonical/installed-layout checks; preserve the 600-line Python ceiling, post-Upgrade Auto consent, explicit-only UAT and downstream adoption boundaries.

## v4.2.0 — ULEDS/Heal distribution and interface coherence

Vendor `PHDK_ULEDS_STANDARD.md`, `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md`, `PHDK_DEVELOPMENT_LEDGER_STANDARD.md`, `PHDK_HEAL_STANDARD.md`, `schemas/uleds-event.v1.schema.json`, four synthetic examples and `scripts/phdk_uleds_validate.py` exactly once. The authoritative `PHDK_COMMANDS.json` contains one `PHDK heal` (read-only plan). Reconcile Help, Scope/Preflight, Capture/Plan/Auto/Check/UAT, Admin, optional observability, documentation, native/skill/agent routing, README, Evolution, version and tests. `DEBUG_DIAGNOSTICS_STANDARD.md` must require exactly four shared-row elements `vX.Y.Z [clipboard] [trash] [🤖]` in all interactive-app surfaces, removing former "exactly TWO controls" contradictions. Heal never implements code, self-runs, launches UAT/Auto or creates infrastructure. Run offline `tests/test_phdk_uleds_policy.py`, validate all four example events, and canonical coherence checks when a permitted runtime is present; otherwise report NOT RUN rather than PASS.

## v4.2.1 — ULEDS portfolio coherence gate

Audit all active installed entrypoints: `PHDK_ULEDS_STANDARD.md` and `PHDK_OBSERVABILITY_ANALYTICS.md` both vendored, `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md` shared robot UI, `PHDK_DEVELOPMENT_LEDGER_STANDARD.md` issue knowledge and `PHDK_HEAL_STANDARD.md` owner-invoked plan-only command. Trace Capture → Plan → Design/UX/stack → PMO/Auto → Secure/Check → explicit UAT → retrospective, documentation, onboarding, Help and agent instructions without creating an autonomous product-maintenance stage. Distinguish an existing app collector from a standard-only specification and treat noninteractive/API-only products proportionately. Run `tests/test_phdk_uleds_policy.py`, offline ULEDS examples and catalog/coherence checks; a missing permitted local runtime is NOT RUN. Protect production data, preserve tenant isolation, and do not claim provider logs or the real 🤖 have been deployed merely because source standards are distributed.

## Scoped read-only database access release coherence (v4.1.0)

Vendor `PHDK_DATABASE_ACCESS_STANDARD.md` exactly once and reconcile `EXECUTION_SCOPE.md`, `technical_stack.md` (installed `TECHNICAL_STACK.md`), `PHDK_PRODUCTION_VERIFICATION.md`, `PHDK_TEST_AUTOMATION_STANDARD.md`, Plan/Auto/Check/Preflight, README, AGENTS/SKILL/native routing and Evolution. The only new authority is owner-task-scoped, least-privilege, bounded **read-only live DB diagnostics** with private/ephemeral secure connection and verified closeout. No new `PHDK db` command, automatic DB probing, local nonhermetic test, UAT, writes, unsafe TCP proxy, credentials, extra infrastructure, or downstream activation. Check `tests/test_phdk_database_access_policy.py` and existing source/coherence tests (or report NOT RUN); repository policy alone is not proof of real transport or SQL execution.

## Universal test automation release coherence (v3.4.0)

Manifest-vendor `PHDK_TEST_AUTOMATION_STANDARD.md`, `scripts/phdk_test_runner.py` and generic example exactly once, and include `PHDK test` in the command catalog and help/native/agent/skill routes. Reconcile `PHDK_PRODUCTION_VERIFICATION.md`, `EXECUTION_SCOPE.md`, `TESTING_STANDARD.md`, `VERIFICATION_LOOP.md`, `PHDK_HOOK_COMPATIBILITY.md`, Plan, Auto, Continuity, PMO, Check, Lifecycle and Delivery: local hermetic unit/contract/in-process tests are allowed, but servers/DB/network/provider/browser and unapproved UAT remain forbidden. Check Python source length <=600, offline synthetic runner tests, accurate failure/status/cleanup and no new infrastructure. Static assertions do not prove downstream project adoption.

## Node.js 26 LTS policy coherence (v3.2.0)

Check that `technical_stack.md` (vendored as `TECHNICAL_STACK.md`), Secure, Plan, Auto, Check, README, Evolution and AGENTS/SKILL/native managed instructions agree: patched **Node.js 26.x Active LTS** for new products; documented still-supported Node 24/22 exceptions only; Node 26 migration recommendation but no unauthorized major change for existing products. Retain same-major patch authority and prioritize EOL Node 20; do not auto-run UAT or provider operations. The source-only `tests/test_phdk_node26_policy.py` validates markers and manifest routing but cannot prove deployed/runtime compatibility or downstream adoption.

## Optional Flexible Data Workspace release coherence (v3.1.0)

Ensure `PHDK_FLEXIBLE_DATA_WORKSPACE_STANDARD.md` is manifest-vendored once and referenced coherently by CRUD, Plan, Design, UX, Check, public reuse/private-module standards, README and managed agent/skill/native routing. The `starter.flexible-data-workspace` public catalog entry must remain `SPECIFICATION_ONLY` with no implementation or downloadability. Run `tests/test_phdk_optional_data_workspace.py` and existing catalog/coherence checks when permitted, or truthfully report NOT RUN. No downstream update, InmotionTitan donor transfer, automatic UAT, provider action or background worker follows from a standards release.

## PHDK 3.0 self-hosting and Python source budget

A canonical release must reject PHDK-owned manifest-vendored Python files longer than **600 physical source lines** (Python `splitlines()`). Canonical `tests/*.py` must satisfy the same limit. An installed `phdk-standards/` checkout checks vendored destinations, not unrelated downstream product code. A violation is a PHDK release defect, never a justification for excluding PHDK from consumers' existing 600-line hook.

The coherent checker is a **three-file** standard-library tool: `scripts/phdk_coherence_check.py`, `scripts/phdk_coherence_routing.py` and `scripts/phdk_coherence_quality.py`. All three must be in the manifest exactly once, copied with the same pinned source SHA and validated in canonical and installed layouts. The entrypoint must stay callable as before. Run `tests/test_phdk_coherence_checker.py` when permitted and demonstrate rejection of an injected oversized vendored file. A source-only PASS never proves semantic quality, UAT, deployment or a private module contribution.

## Vendor provenance and delegation consistency (v3.0.2)

The active `PROJECT_HANDOFF_TO_DEVELOPMENT_KIT_PROMPT.md` and `SPEC_INTERVIEW_PROMPT.md` are now manifest-owned. Earlier installed PHDK versions could have an outdated canonical handoff outside their manifests, so matching VERSION and managed-file hashes cannot alone prove active policy coherence. Read-only Check inventories active supplemental vendor instructions, marks historical verified old PHDK copies as LEGACY_VENDOR_COPY, and distinguishes unproven CUSTOMIZED_UNKNOWN from current owner instructions.

Conservative Upgrade preserves unproven customizations; Force restores all current manifest-owned files and may retire previously manifest-owned obsolete paths or active orphan PHDK copies matching exact historical canonical Git blobs, without destroying unknown extras. Deprecated PMO-exclusive delegation wording is a standards defect. An explicit current owner prohibition on subagents is valid and takes precedence; never disable independent hooks or remove owner restrictions to make a static checker pass.

## Help/catalog consistency (v2.92.0)

Each documented conversational command and alias must appear without collision in vendored `PHDK_COMMANDS.json`, with an existing standard reference. `PHDK_HELP.md` governs read-only output, sourced goal and one safe next-action recommendation. Reconcile manifest, README, onboarding, AGENTS/SKILL/native routing and Help-only read-only Preflight. `scripts/phdk_help.py` must remain offline/network-free/read-only. Run synthetic `tests/test_phdk_help.py` and the static coherence checker where execution is permitted; otherwise report NOT RUN. No static source test proves downstream agent compliance or adoption.

# PHDK Coherence Standard

## Post-UAT Export Modules release routing (v2.91.0)

Vendor `PHDK_POST_UAT_EXPORT_STANDARD.md` and `scripts/phdk_post_uat_export.py` exactly once. Reconcile the explicit-only UAT boundary in Auto with stage-50 UAT and stage-60 Fix closeout, lifecycle, continuity, retrospective, Export Modules, private library, public reuse catalog, README and agent/skill/native entrypoints. Execute `tests/test_phdk_post_uat_export.py` and source coherence checks when permitted. The state JSON is a declaration, not independently proven UAT; candidate inventory never grants export authority, new UAT, cross-repository writes, customer-data disclosure, consumer upgrades, background processes or spending.

## Private module library routing (v2.90.0)

Maintain [PHDK_MODULE_LIBRARY_STANDARD.md](PHDK_MODULE_LIBRARY_STANDARD.md) in the vendored manifest exactly once, with README, Export Modules, Reuse Catalog, Plan and managed agent/skill/native entrypoints aligned. The private library is a separate scoped target, not a public catalog folder. Run `tests/test_phdk_module_library_policy.py` when static source execution is available and report real private-provider creation, rights and release evidence separately. Do not claim a local starter, source-only checker or a public PR proves a private repository exists, a real module has shipped or a consumer has installed it.



## Export Modules release routing (v2.89.0)

Keep `PHDK_EXPORT_MODULES.md`, `scripts/phdk_export_modules.py` and their vendoring manifest entries aligned with the reuse catalog, retrospective, README, current native/agent/skill routing and Evolution/Scope security boundaries. Run `tests/test_phdk_export_modules.py` and the source coherence/catalog checks when execution is available. Source-only inventory proves no runtime quality, license rights, cross-repo portability or approval. Never reclassify an unverified new candidate as `ACCEPTED_VERSIONED`, run automatic UAT or expand scanning beyond the explicitly authorized donor. With only remote connector access, report unavailable canonical repo-wide checks as NOT RUN.

## Learning and critical-change release routing (v2.78.0)

Keep [PHDK_RETROSPECTIVE_STANDARD.md](PHDK_RETROSPECTIVE_STANDARD.md) and [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) aligned with Auto, Plan, completion reporting and the README. Vendor both standards and `scripts/phdk_learning_risk_check.py` exactly once. Run that read-only source checker alongside the existing coherence checker on canonical and installed layouts when those complete source trees are available. `--contracts-only` checks only the two new texts and must not be reported as a full routing/manifest/release PASS.

Review the bounded regression scenarios in `docs/verification/v2.78.0-learning-risk.md`: real publication precedes truthful closeout reporting; draft learning is prepared with the final authorized change; zero findings and blocked runs are valid; no approval/implementation gate or automatic cross-repository issue/PR follows. Conditional risk contracts reuse existing plans, state and machine evidence. Source merge/autodeploy cannot silently execute an unauthorized critical transition; technical delivery, acceptance, cutover authority and execution remain separate. Preserve local-test restrictions, explicit-only UAT, real controls and owner exclusions. Existing AGENTS/SKILL/native routing to Auto/Plan/completion remains the entry path; no new command or reusable authorization flag is introduced.

The marker checker and scenario source review cannot prove agent compliance, deterministic equivalence, sandboxing, recovery, deployment or downstream adoption. A policy text is not an implemented test isolation mechanism. Record unexecuted full-layout checks as NOT RUN rather than substituting a partial corpus or a newly written assertion for repository-wide evidence.

## Portfolio-first policy release routing (v2.74.0)

Keep README philosophy, Evolution, technical stack, reuse catalog, Plan, starter, Check, hosted verification, progressive context and installed AGENTS/SKILL/native entrypoints aligned. Reuse is a default **assessment** when common capabilities plausibly exist, never forced extraction, cross-repo changes or automatic upgrades. The standard stack evolves through reviewed policy/ADR decisions; local safe builds/static checks remain permitted, but Docker, running local servers/databases and local behavioral tests remain excluded. Existing GitHub-connected production (Railway where configured), explicit-only UAT and truthful deployed-version evidence are not changed. Correct stale local in-process test, PMO-only delegation and automatic-UAT prose in INANUTSHELL. The source-only coherence checker guards key markers; it cannot prove package portability, runtime behavior or downstream adoption.

## Documentation contract release routing (v2.73.0)

Before publishing changes to [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md), require the standard and `scripts/phdk_docs_audit.py` in `PHDK_MANIFEST.txt` and inspect entrypoints for coherent interpretation: Capture/Plan logical names versus new versioned paths, existing Design legacy location, active root TASK/STATUS, PMO/Auto milestone updates, read-only bare Check, UAT explicit-only, and bounded delivery checks. `scripts/phdk_coherence_check.py` provides source-only markers; do not claim a project documentation audit or runtime test passed unless actually executed.


## Human-equivalent effort contract routing (v2.75.0)

When revising [PHDK_EFFORT_ESTIMATION_STANDARD.md](PHDK_EFFORT_ESTIMATION_STANDARD.md), check the standard and `scripts/phdk_effort_status.py` are each vendored once, that Plan/PMO baselines precede implementation and Auto/Force/continuity/communications/AGENTS/SKILL/native rules show a nonblocking human-workday progress report. Work must be earned by verifiable output, not elapsed time, and downstream adoption remains independently unverified. Existing UAT, git delivery and environment restrictions remain unchanged.

## Auto session continuity

Verify that Auto, Force, lifecycle, communication and the managed entrypoints give the same answer when the session budget expires with eligible work remaining. The goal stays unfinished, the current session stops with repository links and an accessible status image, and a new conversation reconciles live state before acting. Check the vendored advisor and renderer in both layouts.

## Mandatory canonical release review
Before publishing PHDK, inventory applicable standards, manifest files, scripts, agent entrypoints and changed dependencies. Review contradictory requirements involving Preflight, AUTO/PMO, delegation, UAT/browser permissions, security scope, delivery, and completion evidence. Record exact conflicting files and smallest fixes. Documentation never substitutes for implementation and executed test evidence.

## Preflight policy
Run universal Preflight ONCE at each substantive PHDK command entry; bare `PHDK check` uses a strictly read-only installation/manifest diagnostic (like Help's separate read-only profile) and may not invoke the synchronization helper, since updating first would conceal the inconsistency being audited. For stages inside Auto/PMO, validate upstream handoffs and check newly relevant capabilities without repeating full Preflight. Repeat the universal audit only if installation, VERSION, manifest, or managed instructions have changed or failed integrity checks.

Apply [Stack Security Review](PHDK_SECURE.md#stack-security-review) on explicit Upgrade/Force, including a no-op, and when foreground Preflight actually adopts a new standards version. Reuse unchanged evidence within the active command; refreshing a capability or re-entering a stage alone does not repeat the full stack review. Report standards synchronization, review coverage and security findings independently.

## One Design evolution with two independent choices (v2.88.0)

Verify the **consolidated coded Design decision board** with all material choices, per-item recommendations, one coherent recommended combination, integrated visual/transition preview and one owner approve-all or selected-override response. Treat visual identity and interaction motion as independently traceable decisions within the **same** 25-design stage and one owner acceptance, not separate stages or extra approval gates. Force selects both without a PHDK-imposed wait or fabricated owner sign-off.

The existing `PHDK_DESIGN_SYSTEM.md` remains the **single canonical motion interaction contract**. Check that Plan, Design, Auto/continuity, lifecycle, UX, Designer, Check, explicit-only UAT and installed agent/skill/native entrypoints agree on state transitions, shared tokens, keyboard/focus/ARIA, reduced-motion fallbacks and evidence boundaries. Source guards do not prove a rendered preview, running animation, accessibility or downstream adoption. Preserve the no-local-runtime, no-extra-spend, explicit-UAT and current owner restriction boundaries.

## Release gates
- VERSION, README and newest CHANGELOG release must match and all three files must be included in the vendoring manifest so downstream coherence checks receive the same release inputs.
- Every vendoring manifest source must exist, with unique safe source/destination paths.
- Confirm `PHDK_DEPLOYMENT_VERSION_STANDARD.md` is vendored exactly once, exposed through applicable Auto/Check/Versioning/Delivery/native/agent/skill entrypoints, and reconciled with `EXECUTION_SCOPE.md` and `PHDK_PRODUCTION_VERIFICATION.md`. The only non-UAT **application** probe is the bounded public `GET /health/version`; no generic application health/API/browser testing, ongoing monitoring or unscoped provider writes. Distinct owner-authorized external configuration through `PHDK_BROWSER_CONFIGURATION_STANDARD.md` permits provider-console browser setup and its saved-state readback, not product probing. Coherence tests do not prove any downstream endpoint exists or is deployed.
- Run the static coherence checker and applicable existing repository checks when an execution environment is available. A static pass does not certify semantic coherence or behavior.
- Review full outgoing diff for conflicting instructions and non-vendored new dependencies.
- Review [hook decision routing](PHDK_HOOK_COMPATIBILITY.md#decision-procedure) for ambiguous or conflicting build/packaging/hook commands before executing them, declaring them BLOCKED or asking a related question. Static guards require the trigger in the active agent/Auto entrypoints and installed native managed block, the procedure and six decision-scenario rows, and correctly vendored hook/verification dependencies. Review the scenarios for permitted compiler execution, compiled-application load checks, scoped PHDK repair, owner/unknown provenance and pre-push order. These source checks do not prove script safety, agent compliance, runtime coverage or downstream adoption.
- Review Stack Security Review routing across Upgrade, Preflight, Plan, Check, delivery and managed entrypoints. Preserve the supported Active LTS / Maintenance LTS selection rule, current official advisory evidence, declared/resolved/build/deployed distinctions and independent `STANDARDS_SYNC`, `STACK_REVIEW_COVERAGE` and `STACK_SECURITY_STATUS` outcomes. Synchronizing safer standards must not certify or silently remediate the product. The static checker validates contract markers, routing and manifest dependencies and rejects known obsolete sync-only, Node 20 minimum and local-test clauses; it does not look up advisories, establish exploitability or verify a deployed runtime.
- Run the checker against both the canonical checkout and the vendored `phdk-standards/` layout when distributing a change. Canonical existence checks use manifest sources; installed-layout existence checks use mapped destinations, including renamed uppercase files. Validate every source/destination path and byte-compare the distributed manifest separately; a static policy pass alone does not prove a faithful sync.
- Review [phase-transition reconciliation](MAIN_DELIVERY_STANDARD.md#phase-transition-reconciliation) across Plan, task records, delivery and managed entrypoints. Check restriction provenance, lifetime, closure/supersession evidence and preserved history; keep owner authorization, technical permission, cost authorization and UAT authorization separate. Static guards require the active contract sections, record fields, routing references and vendored dependencies. Their presence neither grants permission nor proves that an executor accepted a transition; validate actual operation evidence separately.
- Check that explicit UI acceptance records functional and workflow UX results in the case verdict, follows the rendered walkthrough, and can reject a visually unusable journey with successful transactions. Verify the evidence rules in both canonical and vendored layouts.
- Verify that eligible tabular CRUD surfaces route to empty templates, format-specific imports, scoped populated exports and run-generated fixtures. Check that a generated substitute cannot prove a missing template download.
- Verify the write-through defect register and repair-to-retest evidence routing. A source guard or structurally valid report cannot certify a fix on a deployed product.
- Verify that the pre-live MFA decision remains restricted to a verified synthetic hosted target, uses a real provider-issued credential and preserves separate JWT, MFA and go-live evidence.
- Verify that explicit Prep routes to the synthetic identity standard, its Company Co topology and its offline planner. Distinguish plan generation, provider provisioning, switched business journeys and direct-login evidence.
- Reconcile explicit-only UAT throughout instruction bodies, lifecycle sequences, completion examples and managed installation blocks. Auto/Force must leave UAT Prep/UAT/Fix `DEFERRED — OWNER OPT-IN`, report `UAT NOT RUN` separately from development, and never require acceptance to finish delivery. Verify that explicit `PHDK uat` includes necessary Prep, standalone `PHDK uat prep` does not initiate acceptance, and Fix requires its explicit invocation or authorization within an active explicitly initiated UAT. A precedence header does not excuse contradictory body text.
- The static checker rejects known legacy automatic-UAT clauses, unsafe unscoped live local-runtime test directives, non-deferred Auto acceptance rows and missing managed authorization markers. Its local-runtime guards target specific unsafe isolated-suite/unit/in-process instructions, not generic test mentions, prohibitions or decision scenarios. These bounded source checks do not prove semantic completeness, runtime behavior, user authorization or downstream adoption; retain full diff review. Archived changelogs and evidence reports are not current instruction sources.
- Reconcile PR checks, reviews, target main SHA, version and commit evidence after merge.
- Do not claim COMPLETE for untested behavior, open required PRs, or unverified remote main.

- Review [post-merge workspace closeout](PHDK_GIT_WORKSPACE_CLOSEOUT.md) routing through Auto, PMO, native agent/skill entrypoints, lifecycle and delivery. Verify both the distributable standard and `scripts/phdk_git_closeout.py` are in the manifest, that local main is updated only by safe fast-forward, and that branch/worktree cleanup preserves dirty, exclusive and unknown ignored data. The helper's presence never proves a local cleanup actually ran; require milestone-specific evidence and explicit remote-only dispositions.

- Verify historical and continuous **local-only** Git hygiene routing across Preflight, Auto, PMO, Check and native/agent/skill entrypoints, with `scripts/phdk_git_history_cleanup.py` safely vendored alongside `phdk_git_closeout.py`. The bounded first-run inventory is foreground-only, proof-backed and absent from bare Upgrade. Neither helper may push remote branch deletions, force-update remote refs or count retained GitHub branches as incomplete local cleanup. Unknown local data, mismatched head SHAs, open PRs and actual GitHub controls retain local work. Remote heads are read-only evidence; deletion is a separate specifically owner-authorized task.

## Audit report
Use PHDK_COHERENCE_REPORT.md with baseline SHA, timestamp, scope and coverage; categorized findings (CONFLICT, GAP, RISK, VERIFIED, UNVERIFIED, N/A), severity, evidence, owners, remediation and exact next action. Distinguish sampled checks from exhaustive audit. A new conversation may run a fresh review on request; no passive background monitoring or inferred authorization to change unrelated repositories.
