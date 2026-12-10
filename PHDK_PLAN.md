## Cumulative scope and owner choices (v5.1.0)

Preserve earlier commitments when extending a plan. Record an explicit owner reduction separately; evaluate nonautomatic standards and prepare concrete owner choices rather than silently excluding them. Follow [Auto continuity](PHDK_AUTO_CONTINUITY.md#cumulative-mandate-and-standard-application-choices-v510), [completion proof](PHDK_COMPLETION_GATE.md#cumulative-auto-completion-proof-v510) and [Secure choices](PHDK_SECURE.md#nonautomatic-standard-application-decisions-v510).

## v4.2.0 — Plan the ULEDS/🤖 continuous improvement baseline

For every new interactive product, include actual, tested application work to implement `PHDK_ULEDS_STANDARD.md` (four event channels and contract), `PHDK_CONTINUOUS_IMPROVEMENT_STANDARD.md` (shared `vX.Y.Z [clipboard] [trash] [🤖]` widget, support chat and contextual component selection) and `PHDK_DEVELOPMENT_LEDGER_STANDARD.md` (persisted incidents/requests/decisions). Use existing approved storage, minimize payloads/cost, design RBAC/tenant/sensitive-form exclusions and retention/erasure, stable component IDs, support fallback without paid LLM, schema migration strategy and hermetic tests. `PHDK_HEAL_STANDARD.md` is an owner-invoked analysis/plan only and not a reason to provision or execute code. For brownfield projects create an owner-authorized scoped milestone; no automatic downstream updates.

## v4.1.0 — Plan data investigations without spawning test infrastructure

For a task that actually requires persisted-state evidence to plan or repair a feature, consult [PHDK_DATABASE_ACCESS_STANDARD.md](PHDK_DATABASE_ACCESS_STANDARD.md). Prefer source/schema/migration evidence first, then only necessary, current owner-authorized and bounded read-only live database diagnostics with target, role, privacy and cleanup constraints. Do not routinely access production merely because a database exists; no scripts/new commands/new services, speculative sampling, writes or UAT from Plan.

## Risk-based test recipe (v3.4.0)

For current and future projects, use `PHDK_TEST_AUTOMATION_STANDARD.md` to select focused tests for material changed behavior. Reuse existing project-native commands via a minimal `tests/phdk-tests.json`, only when applicable. Separate short hermetic local unit/contract/in-process coverage from real API/browser/integration acceptance, which remains explicitly opt-in UAT. No universal framework requirement, route-combination explosion, new test infrastructure or per-milestone ceremony.

# PHDK Plan Standard

## Plan effective post-quantum protection (v4.4.0)

Apply [PHDK_CRYPTOGRAPHY_STANDARD.md](PHDK_CRYPTOGRAPHY_STANDARD.md) within the existing architecture and milestone plan. Reuse one project-owned cryptographic inventory with the Stack Security Review; record purpose, data confidentiality lifetime, transport/at-rest/signature boundary, dependency/provider support and source versus deployed evidence. Prioritize long-lived confidential information exposed to capture now and decryption later.

For each applicable boundary, plan actual supported PQC implementation, migration/rollback and focused verification. For TLS, identify both peers and every termination hop before selecting TLS 1.3 hybrid `X25519MLKEM768`. Distinguish post-quantum key establishment from authentication and signatures; a supported runtime alone is insufficient. A demonstrated compatibility constraint needs its scoped exception, responsible owner, review/expiry date and next action; unknown support needs investigation, not an invented exception or completed protection claim.

New projects include compatible PQC work in their implementation scope. Existing projects distinguish authorized compatible source changes from material breaking migrations, provider/key operations or new spending that need their own scope. Reuse existing plans and evidence; do not create another command, stage or standing scan. Planning does not execute UAT or live TLS/database probes.

## Deliverable-first milestones (v3.3.0)

Apply `PHDK_DELIVERY_STOP_LOSS_STANDARD.md` in existing `MILESTONE_PLAN.md`: ID, concrete capability/enabling base, dependency order, included/excluded scope, critical controls, permitted technical evidence, source target, and actual PR/remote SHA closure criterion. WIP one. Avoid giant domain buckets and unsafe artificial splitting of auth/schema/migrations. The execution plan must produce incremental verifiable deliveries, not only workstream activity.

## Optional tabular workspace proposal (v3.1.0)

When actual user journeys warrant richer multi-record operations, consult `PHDK_FLEXIBLE_DATA_WORKSPACE_STANDARD.md`. Recommend the opt-in profile **per resource** in the existing consolidated setup decisions, specifying relevant capabilities, roles, cost, REUSE/ADAPT/BUILD and baseline CRUD alternative. Record the owner's accept/subset/decline choice and selected capabilities in existing UX/resource matrices. Public catalog `starter.flexible-data-workspace` is `SPECIFICATION_ONLY`, not code that can be downloaded. Without explicit owner opt-in (including Auto Force), do not add optional grid features; preserve baseline CRUD and mandatory data exchange.


## Optional private modules library (v2.90.0)

During reuse assessment, consult the sanitized public `PHDK_REUSE_CATALOG.json` as before. If a private module could fit and the current task has real scoped access, consult [PHDK_MODULE_LIBRARY_STANDARD.md](PHDK_MODULE_LIBRARY_STANDARD.md) and its private catalog as **separate** evidence. A private snapshot is not automatically accepted or installable; choose REUSE only for an accepted, compatible, actually accessible version. No private repo access, code copying, remote creation or project upgrade follows from Plan alone.



## Canonical Plan artifact location (v2.73.0)

Read [PHDK_DOCUMENTATION_STANDARD.md](PHDK_DOCUMENTATION_STANDARD.md) and `docs/INDEX.md` where present. The uppercase names under **Canonical Plan artifacts** are logical contracts, not a requirement to create root-level duplicates. New and materially revised Plan artifacts live under `docs/plans/<kebab-name>.vN.md` (solution/repository/UX architecture, requirements traceability, milestone and implementation plans); individual ADRs and the decision ledger live in `docs/decisions/` with stable IDs. Record draft versus active revisions and source/decision links, refresh `docs/INDEX.md`, and update root `TASK.md` for current execution. Reuse coherent legacy root paths until a safe, scoped migration; do not rewrite all plans merely to change filenames. Plan and Auto's intent-to-implementation reconciliation still use complete, current content.


## Current PHDK baseline and scope

At Plan entry or material replanning, complete or reuse valid `PHDK_PREFLIGHT.md` evidence before deriving the brief, plan and worker tasks. Load the adopted PHDK `VERSION`, `EXECUTION_SCOPE.md`, this standard, `MAIN_DELIVERY_STANDARD.md` and the relevant specialist rules. Verify current canonical `main`/version when access is available and synchronize only through the existing conservative Preflight/Upgrade contract. Do not overwrite downstream owner decisions or repeat universal Preflight when its verified baseline remains unchanged.

Record the adopted PHDK version/ref, canonical version/ref actually verified, check date and applicable rule paths in the existing `IMPLEMENTATION_PLAN.md` and link them from its handoff. Use `UNKNOWN` for unavailable refs and `UNVERIFIED` for upstream freshness that could not be checked; an installed or copied version is not proof of the latest standard. Apply Preflight's existing safe-continuation rules to an unavailable or conflicting update.

Derive briefs and tasks from that baseline and the actual current owner request. Use the [restriction record](TASK_TRACKING_STANDARD.md#restriction-record) for every operative delivery limit, including its provenance, phase scope and closure condition. A planning choice or worker-only draft-PR limit introduced by the assistant is not an owner prohibition on integrating the whole goal. Link restrictions by ID instead of copying unexplained bans into later phases. Before construction moves to publication, apply [phase-transition reconciliation](MAIN_DELIVERY_STANDARD.md#phase-transition-reconciliation); completing Plan or a milestone does not itself authorize an expanded scope, UAT or spending.

## Risk-based critical-change contract (v2.78.0)

Apply [PHDK_CRITICAL_CHANGE_STANDARD.md](PHDK_CRITICAL_CHANGE_STANDARD.md) when the authorized change materially affects integrity, value, permissions/tenant isolation, irreversible effects or operational continuity, regardless of greenfield/brownfield or business sector. Otherwise record a brief justified NOT_APPLICABLE. Keep the contract in the existing indexed plan: source/target baseline, characterization and domain invariants, decision authority/tolerances, permitted verification and evidence, and transition/recovery prerequisites where relevant. Map it to milestones and pass it to Integration/Check/delivery; do not create a parallel task or approval ledger.

Distinguish TECHNICALLY_DELIVERED, ACCEPTED, CUTOVER_AUTHORIZED and CUTOVER_EXECUTED without changing existing machine-gate fields. Material business semantics are not routine Auto Force defaults. Preserve explicit owner exclusions and revalidate affected assumptions when standards/candidate inputs change; this is not version pinning or permission to skip security Preflight. Authoring synthetic characterization cases does not authorize executing local behavioral tests, provisioning an environment, initiating UAT or touching real data. Inspect autodeploy/startup migration effects so source delivery cannot silently trigger an unauthorized operational transition.

## Default Node.js runtime selection
For Node.js stacks, follow [technical_stack.md](technical_stack.md#official-nodejs-26-lts-selection-and-migration-policy-v320) and the [Stack Security Review](PHDK_SECURE.md#stack-security-review). **New projects MUST target patched Node.js 26.x Active LTS** by default, documenting any supported Node 24/22 Maintenance LTS fallback with reproducible incompatibility, ADR, EOL and Node 26 revisit date. For **existing projects**, recommend a Node 26 migration with dependency/native/host compatibility matrix, authorized scope, static evidence and rollback/deployment plan; do not silently execute a major upgrade in Plan, Auto or Force. Continue permitted same-major security patches on a supported runtime, flag Node 20/EOL for prioritized migration and preserve real owner/provider/security boundaries. Record declared, resolved, build and observed deployed major/patch versions separately; missing deployed evidence remains UNVERIFIED.


## Risk-proportionate tenant isolation and encryption

For multi-tenant plans, apply `PHDK_TENANT_RISK_STANDARD.md` and consume `TENANT_RISK_ASSESSMENT.md`. Compare justified shared RLS versus dedicated database/infrastructure architectures and baseline versus additional field-level/per-tenant-key encryption, along with risk reduction, cost and operations. Record risk tier, owner-approved choice or DECISION REQUIRED in `ADMIN_ARCHITECTURE.md`; map selected controls, migration/rollback and UAT verification to `MILESTONE_PLAN.md`. Never silently provision infrastructure or convert live data.

## Mandatory milestone planning and project-management model

Apply `PHDK_PROJECT_MANAGEMENT_STANDARD.md` during Plan. Classify the delivery approach as predictive, adaptive or hybrid from actual requirement stability/uncertainty, then create or refresh `MILESTONE_PLAN.md`.

Milestones are value/acceptance boundaries, not PHDK lifecycle stages. Every in-scope commitment and implementation task/workstream must map to a milestone. Each milestone needs a stable `MS-###` ID; the concrete user capability gained and representative journey the user can complete; linked requirements; included scope/workstreams/tasks and explicit exclusions; dependencies; material risks/domain impacts; acceptance criteria and permitted evidence; an evidence summary distinguishing what is working, simulated/mocked and `NOT RUN`/`UNVERIFIED`; delivery target and applicable authorization reference; expected SemVer impact; UAT user-goal intent; and the next milestone or terminal goal. Prefer vertical, independently coherent increments; do not reserve an exact version number during planning because current `main` may advance before delivery. A screen, mock, scaffold or isolated infrastructure layer is not a complete user capability unless the milestone explicitly defines and verifies that enabling capability.

Inside Auto/Auto Force, completing a milestone triggers the milestone publication gate: relevant verification → version reconciliation/bump → version-prefixed commit → scoped PR → merge to `main` → remote SHA/version readback → continue from refreshed `main`. Ending Capture, Plan, Design, PMO, UAT or another lifecycle stage by itself never triggers a version.

When available, prefer the planning/task-breakdown and detailed implementation-plan capabilities registered in `SKILLS_REGISTRY.md`; PHDK's milestone, authorization and delivery rules override any external skill's checkpoint/commit/approval conventions.

## Estimating human-equivalent effort (v2.75.0)

Follow [PHDK_EFFORT_ESTIMATION_STANDARD.md](PHDK_EFFORT_ESTIMATION_STANDARD.md). Plan decomposes `MILESTONE_PLAN.md` sufficiently to estimate human-focused hours per value milestone with integration, security and technical delivery once, documenting assumptions/uncertainty. The initial figure is provisional until PMO finalizes workstreams or a single-workstream Auto confirms its scope. Show the baseline after that decomposition but **before** implementation begins; it does not request another approval, predict AI runtime or imply calendar dates.

## Portfolio reuse and stack policy

**Portfolio-first:** begin with `technical_stack.md` and the actual project's compatible architecture. The defined, evolvable default exists so knowledge, modules and operational practices transfer across related projects, not to impose unnecessary brownfield rewrites. Record material exceptions in architecture decisions; do not silently introduce new platforms or provider changes.

**Reuse-first:** before implementing a common capability that plausibly repeats across projects, consult `PHDK_REUSE_CATALOG_STANDARD.md`, relevant already shared/installed modules and `PHDK_REUSE_CATALOG.json`. Compare **REUSE, ADAPT and BUILD** rather than assuming a catalog listing is an implemented or suitable package.

When material, create/update `REUSE_ASSESSMENT.md` with fit, integration cost, maintenance burden, dependencies, compatibility, security, license and evidence, then map the decision to the affected milestone/tasks. Only `ACCEPTED_VERSIONED` entries may be selected as REUSE; candidate/reviewed implementations require current-project revalidation and may be considered for ADAPT, while `SPECIFICATION_ONLY` has no implementation. Identify promising donor modules without delaying the active project merely to generalize them; contribution/extraction can follow after the product capability works.

A delivered capability can become a separately authorized **proposed** shared-package contribution, never an automatic cross-project edit. Preserve the existing GitHub-connected production route and the local-build/hosted-UAT boundary in `PHDK_PRODUCTION_VERIFICATION.md`.


## Mandatory product UX/UI planning and Design handoff

For every user-facing interface, implement `PHDK_UX_UI.md` in greenfield or brownfield mode. Plan must produce `UX_RESEARCH_BASELINE.md`, `UX_JOURNEYS.md`, `UI_DESIGN_SYSTEM.md`, and `UX_UI_DECISIONS.md` alongside `UX_ARCHITECTURE.md`, link critical journeys to requirements and implementation tasks, and preserve valid existing workflows in redesigns. Do not declare Plan exit passed with these missing, unless the current scope has no applicable UI and has documented N/A.

Plan fixes the technical stack, content/navigation architecture, existing brand constraints and draft design-system/component boundaries. **Final visual selection belongs to `PHDK design`, stage 25-design, after Plan and before affected UI implementation.** Mark pending aesthetic choices explicitly in the existing design artifacts; do not demand a finished approved style guide as a prerequisite to entering Design. Design refines the same files with references, consolidated coded choices, separately attributed motion decisions, composite previews/state storyboards, tokens/component mappings and provenance, then updates affected implementation/milestone tasks.

Normal Auto and standalone Design show one full coded visual/motion choice map, recommended bundle and integrated preview; the owner approves all or overrides selected codes, with final acceptance after material preview changes. Auto Force makes and records the choices as `AGENT_SELECTED_AUTO_FORCE` and continues without a PHDK visual-approval pause. Reuse valid owner decisions; preserve actual owner restrictions and the no-local-runtime/no-Docker/no-new-environment boundary in `PHDK_PRODUCTION_VERIFICATION.md`. A plan, generated mockup or source specification is not runtime verification.

## Mandatory administration architecture

Apply `ADMIN_CONSOLE_STANDARD.md` to every applicable portal. Define `ADMIN_ARCHITECTURE.md`, `ADMIN_CAPABILITY_MATRIX.md`, `ADMIN_SETTINGS_REGISTRY.md`, and `AI_WORKFLOW_CATALOG.md` (only if AI applies) as required Plan/evolving implementation outputs. Fix the authorized tenancy decision, platform vs tenant admin ownership, server-side permissions, isolation boundaries, protected secret storage, UAT profile-switch mechanism, navigable Configuración tabs, localization/themes, backup and audit flow, integration/AI graph input/output contracts, migrations and rollback, and explicit source/API/test traceability. Break missing functions into actual UI+API+DB+test work, never just documentation scaffolding. Document unknown sensitive decisions rather than silently promoting single-tenant to multi-tenant.

## Mandatory resource CRUD architecture

Include template download, populated native XLSX export and each applicable import format in the existing resource × role × surface matrix under the [tabular data exchange standard](TABULAR_DATA_EXCHANGE_STANDARD.md). Record authorized fields, import/approval permissions, tenant boundaries and justified exceptions.

For applicable apps, apply `CRUD_STANDARD.md`: inventory managed entities, role and public exposure, document `CRUD_MATRIX.md` per resource × role × surface, resolve admin detail access and appropriate C/R/U/D policies with backend authorization, and plan exceptions and test coverage. Include the matrix in Plan handoffs. Do not assume all roles get full CRUD.

## Mandatory full-inventory Plan coverage

Follow `PHDK_COMMITMENT_STANDARD.md`. Consume `PHDK_COMMITMENTS.md`, and generate `PHDK_COMMITMENT_COVERAGE.md` retaining visibility of every confirmed ID. Map **every confirmed ID in the current authorized goal** to requirements, design decisions, implementation tasks/workstreams, dependencies and acceptance evidence; fail the Plan exit gate if any such ID is unowned or omitted without a documented blocker. Mark other commitments outside this run's scope without executing, cancelling or silently deferring them. Missing implementation of a confirmed in-scope requirement stays linked to that commitment and is executed by Auto. Return genuinely new outcomes outside the goal or indispensable material decisions unresolved by current rules/decisions to Capture for owner scope confirmation; preserve original plan and ledger history.

Under active AUTO FORCE, [Propose missing definitions and solutions](PHDK_AUTO_CONTINUITY.md#propose-missing-definitions-and-solutions) takes precedence over generic requests for missing specifications. The assistant supplies concrete behavior and acceptance criteria for gaps already implied by the authorized outcome: recover relevant current standards and product decisions, choose reasonable safe reversible defaults, identify useful configuration, and record assumptions and rationale in the existing Plan/decision artifacts. Then implement the inferable authorized work; do not ask the owner to design every detail or recommend dropping required capabilities to finish. For visual choices, first complete the applicable Design baseline under `PHDK_DESIGN.md` without a FORCE owner-selection wait.

For a genuinely new indispensable material decision that cannot be resolved within that mandate, present the recommended definition and its impact, ask only for the specific remaining choice, and continue independent work. Existing user decisions and non-goals remain binding. Standalone Plan and audit-only requests retain their planning/read-only boundaries; this rule does not activate implementation outside an authorized parent goal.

## Command and purpose

Before substantive execution, run the universal preflight in `PHDK_PREFLIGHT.md`. Inside a lifecycle run, verify the Capture handoff and required Capture artifacts from `PHDK_LIFECYCLE.md` before making architecture decisions. Verify the active PHDK installation/version and inspect/use stage-relevant available skills from `SKILLS_REGISTRY.md`, unless the user explicitly disabled them.

`PHDK plan` turns the captured product intent and requirements into a professional solution architecture and executable delivery plan.

It runs after `PHDK capture` when a project needs architectural definition, architectural reconstruction, or a concrete implementation plan.

Plan has two operating modes:

1. **Greenfield** — design the target architecture from the requirements and PHDK standards.
2. **Brownfield** — inspect the architecture that already exists, preserve valid decisions, identify gaps/debt/inconsistencies, define a target architecture, and create an incremental convergence plan from the current state.

Plan does not blindly scaffold or rewrite an existing repository. Existing code and architecture are first-class evidence.

Choose the mode from actual product implementation. A readable repository containing only requirements, PHDK files or a scaffold is greenfield for the required product development, even though the repository already exists. Reuse its established intent and decisions. An unreadable/incompletely inspected source tree is UNVERIFIED, not evidence of absence. For a partial product, preserve working parts and plan the missing behavior.

## Inputs

Use the strongest available sources:

- `PROJECT_INTENT.md`
- `PROJECT_BRIEF.md`
- `PRD.md`
- `FEATURES.md`
- `REQUIREMENTS_TRACEABILITY.md`
- `docs/intents/*-intent.md`
- `ARCHITECTURE_DECISIONS.md` / ADRs
- current source/repository layout
- package/workspace configuration
- routes/API boundaries
- schema/models/migrations
- auth/RBAC
- integrations
- deployment/build configuration
- design system/UI structure
- current TASK/STATUS
- applicable PHDK standards

If Capture artifacts are missing or materially incoherent, recommend or run `PHDK capture` first when the parent command authorizes the full lifecycle.

## Greenfield: design the target architecture

For a new project, derive an architecture that satisfies the captured intent and requirements while conforming to applicable PHDK standards.

Do not mechanically choose complexity. Tailor the architecture to the product.

Where the PHDK default stack applies, prefer the standard monorepo architecture unless project constraints/decisions justify another shape:

```text
repo/
├── apps/
│   ├── web/
│   └── api/
├── packages/
│   ├── db/
│   ├── ui/
│   ├── validators/
│   ├── config/
│   └── ai/        # only when AI applies
└── ...
```

Typical default responsibilities:

- web: Next.js application/UI
- api: NestJS/Fastify application services/API
- database: PostgreSQL via the PHDK data layer conventions
- shared packages: reusable contracts/UI/config/validation/domain utilities
- AI: centralized provider-agnostic package only when AI actually applies

A different architecture is valid when product requirements, constraints, scale, existing platform, deployment model, or documented ADRs justify it.

## Brownfield: architecture reconstruction and convergence

When meaningful product implementation already exists, Plan must first document **Current State** before proposing change.

Inspect:

- workspace/repo topology;
- apps/services/packages;
- runtime boundaries;
- database and data ownership;
- APIs/events/integration contracts;
- auth and permission boundaries;
- deployment boundaries;
- shared libraries and coupling;
- UX/navigation/information architecture;
- testing/observability/security architecture;
- AI architecture when applicable;
- known technical debt and migration constraints.

Classify each important existing architectural element:

- **KEEP** — aligned and healthy;
- **EVOLVE** — valid direction but needs improvement;
- **REPLACE** — materially conflicts with requirements/standards;
- **UNKNOWN** — evidence insufficient;
- **LEGACY** — retained temporarily for compatibility/migration.

Never replace working architecture merely because a PHDK default is different.

Produce a gap map:

```text
Current State → Gap / Risk → Target State → Migration Step → Validation
```

The target architecture must be reachable incrementally from the current repository without requiring an unnecessary rewrite.

## Canonical Plan artifacts

Create or refresh:

### 1. SOLUTION_ARCHITECTURE.md

The system-level architecture.

Required sections:

- architecture goals and intent links;
- current-state summary (brownfield);
- target-state overview;
- system/context boundaries;
- major components/services;
- responsibility boundaries;
- runtime/deployment topology;
- data architecture;
- integration architecture;
- auth/security boundaries;
- AI architecture when applicable;
- observability/diagnostics;
- reliability/performance expectations;
- architecture risks/tradeoffs;
- migration/convergence strategy;
- diagrams (Mermaid preferred when useful);
- open architecture decisions.

### 2. REPOSITORY_ARCHITECTURE.md

Defines how the codebase should be organized.

Include:

- mono/polyrepo decision and rationale;
- apps/services/packages;
- package responsibilities;
- dependency-direction rules;
- shared contracts/types;
- database package/schema ownership;
- route/API organization;
- test layout;
- configuration/env ownership;
- generated-code policy;
- shared/global files;
- build/release boundaries.

For brownfield projects, include current vs target layout and migration steps.

### 3. UX_ARCHITECTURE.md

Conceptual UX/UI architecture, not merely visual styling.

Include:

- actor/role entry points;
- information architecture;
- navigation model;
- route hierarchy;
- primary flows;
- admin vs user surfaces;
- responsive strategy;
- loading/empty/error/success/permission states;
- accessibility assumptions;
- design-system/component boundaries;
- conceptual screen/page inventory;
- optional low-fidelity Mermaid/ASCII flow diagrams.

Do not invent branding or visual art direction unsupported by intent. Standalone Plan records constraints and unresolved aesthetic choices; the explicit `PHDK design` command or the Design stage included in an authorized Auto goal supplies the graphical design scope. Final visual choices follow that stage's mode policy before dependent UI coding.

### 4. MILESTONE_PLAN.md

Define the ordered value-delivery roadmap required by `PHDK_PROJECT_MANAGEMENT_STANDARD.md`. Map milestones to commitments, requirements, user capability/journey, included/excluded scope, workstreams/tasks, dependencies, risks, acceptance evidence, working/simulated/not-run evidence, delivery target/authorization, expected SemVer impact, UAT user-goal intent and next milestone. Record actual IMPLEMENTED/PUBLISHED/DEPLOYED/ACCEPTED state and version/PR/main evidence only after execution. Include the selected Design baseline as a dependency for applicable UI work, not as a mandatory separate release milestone.

### 5. IMPLEMENTATION_PLAN.md

The executable delivery plan.

Every step must contain:

- stable Plan ID, e.g. `PLAN-001`;
- intent/requirement/feature links;
- inspected implementation state, existing source/evidence, and the exact missing behavior, with routine definitions supplied by the assistant under the FORCE rule above when applicable;
- outcome;
- prerequisites/dependencies, including the applicable selected Design baseline for UI tasks;
- exact components/files/packages likely affected;
- implementation steps;
- data/schema/API implications;
- security/risk notes;
- validation;
- UAT impact;
- rollback/migration considerations;
- recommended workstream grouping;
- done criteria.

Order the plan by dependencies, not by document order.

### 6. ARCHITECTURE_DECISIONS.md

Create or update the project architecture-decision ledger when material decisions exist.

For each decision:

- ADR/decision ID;
- context;
- options considered;
- decision;
- rationale;
- consequences;
- requirement/intent links;
- status;
- migration impact.

Do not overwrite historical decisions silently. Supersede them explicitly.

### 7. TASK.md integration

Plan translates the approved architecture/implementation sequence into actionable task structure.

`TASK.md` should identify:
- current project goal;
- workstream-ready tasks;
- dependencies;
- sequence;
- shared integration points;
- completion criteria;
- planned verification;
- adopted PHDK baseline and links to applicable restriction IDs, with the current delivery scope and any recorded phase transition.

TASK remains execution context, not permanent product requirements or reusable authorization.

## Architecture dimensions Plan must evaluate

Use only applicable dimensions:

- system context and external actors;
- frontend/web/mobile;
- backend/API/services;
- data/storage;
- domain boundaries;
- auth/authz;
- tenancy;
- integrations;
- event/async flows;
- caching/queues where justified;
- AI/LLM architecture;
- imports/ETL;
- payments;
- notifications;
- content/CMS;
- security/privacy;
- audit/observability;
- performance/scalability;
- resilience/recovery;
- internationalization;
- accessibility;
- deployment/runtime boundaries;
- repository/build architecture;
- testing architecture;
- migration/backward compatibility;
- UX/information architecture.

Do not introduce infrastructure/services merely because they are common architectural patterns.

## Architecture quality gate

Before Plan is complete:

- the adopted PHDK baseline and any upstream-verification limits are recorded;
- critical-change applicability and the required risk contract or justified NOT_APPLICABLE are recorded under `PHDK_CRITICAL_CHANGE_STANDARD.md`;
- operative restrictions have classified provenance, scope and, for phase limits, a closure condition in the linked task record;
- every P0 requirement maps to a target architecture capability;
- all major components have clear responsibilities;
- dependency direction is explicit;
- data ownership is explicit;
- auth/security boundaries are explicit where applicable;
- external dependencies are explicit;
- shared/global surfaces are identified for PMO;
- major architecture decisions are recorded;
- migration steps exist for brownfield gaps;
- implementation ordering is dependency-safe;
- UX route/flow architecture covers all P0 workflows;
- applicable Design inputs and unresolved visual choices are ready for stage 25;
- unresolved material decisions are explicit.

## Relationship to PMO

Plan supplies PMO with the architecture and executable decomposition; Design supplies the selected visual baseline for applicable UI workstreams.

Recommended chain:

```text
Capture → Plan → Design → PMO / implementation
```

PMO should derive workstreams primarily from `IMPLEMENTATION_PLAN.md`, requirements/features, architecture ownership boundaries, the selected Design baseline and current repo state.

Plan proposes workstream groupings but does not activate them. PMO owns portfolio confirmation and coordination. It may organize or execute genuinely independent authorized non-UI work while an ordinary Auto design choice is pending, but cannot bypass the affected UI design dependency.

## Relationship to Auto

Standalone `PHDK plan` produces architecture/planning artifacts and stops unless a parent request includes execution. Its completion response identifies `PHDK design` as the next applicable step without silently activating it.

Full `PHDK auto` uses Plan as an internal lifecycle stage after Capture. After Plan, immediately execute/reuse applicable `PHDK design` before UI workstream implementation. **Auto asks the unresolved visual choices and waits for the owner; Auto Force chooses, records AGENT_SELECTED_AUTO_FORCE and continues.** No second development command is needed after the applicable decision. Continue the complete authorized scope, including greenfield construction when code is absent, while preserving valid code and independent permitted work. A completed plan or design package proves readiness to execute, not implemented or accepted behavior.

## Lifecycle handoff

When Plan completes or is reused inside a lifecycle run:

- create `docs/phdk/lifecycle/<run-id>/20-plan/HANDOFF.md`;
- snapshot the material Plan outputs, including `SOLUTION_ARCHITECTURE.md`, `REPOSITORY_ARCHITECTURE.md`, `UX_ARCHITECTURE.md`, draft design artifacts, `MILESTONE_PLAN.md`, `IMPLEMENTATION_PLAN.md`, relevant architecture decisions, and TASK integration;
- record the architecture quality/exit gate;
- link the adopted PHDK baseline, current restriction IDs and any reconciled phase-transition record; preserve earlier snapshots as history;
- link the applicable critical-change contract and its material unresolved decisions, verification permissions and recovery prerequisites;
- declare what Design must verify before visual selection, or why Design is NOT APPLICABLE for this scope;
- retain the architecture/dependency inputs that PMO will consume after the Design gate.

Design verifies the technical/content baseline, existing decisions and components; it refines only affected planning outputs. PMO must validate `IMPLEMENTATION_PLAN.md`, ownership/dependency boundaries, relevant ADRs and the applicable `25-design/HANDOFF.md` before dependent UI execution.

## Completion response

At completion, explain:

- whether Plan operated greenfield or brownfield;
- current architecture summary when applicable;
- target architecture;
- major decisions/tradeoffs;
- recommended repo topology;
- workstream decomposition;
- migration/convergence plan;
- unresolved decisions and the next applicable Design choice.

Then list/link:

- `SOLUTION_ARCHITECTURE.md`
- `REPOSITORY_ARCHITECTURE.md`
- `UX_ARCHITECTURE.md`
- `IMPLEMENTATION_PLAN.md`
- `UI_DESIGN_SYSTEM.md` and `UX_UI_DECISIONS.md` when UI applies
- `ARCHITECTURE_DECISIONS.md` when created/updated
- `TASK.md` when updated

State clearly that Design and PMO/Auto execution use these artifacts as the architectural source of truth; the selected visual baseline is finalized in Design.
