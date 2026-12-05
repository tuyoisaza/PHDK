# PHDK v4.4.0 cryptography release audit

Recorded: 2026-12-05. This is the reviewed prepublication candidate; final PR/merge and remote-main evidence supersede this checkpoint.

## Goal and authority

Implement the owner's approved post-quantum recommendation in canonical PHDK and bump the version. The repeated instructions to execute authorize normal branch/PR/main delivery; no new confirmation is required. Baseline main: `68d66649172838ac40b789e09eea6c7224c2482c`, version `4.3.0`. Candidate: `phdk/v4.4.0/post-quantum-default`, version `4.4.0` (MINOR).

The outcome is **Post-Quantum by Default, Compatibility by Exception**: applicable authorized work implements supported, maintained, interoperable PQC. A readiness plan cannot close an available in-scope implementation. This is a standard/tooling release; it does not alter an existing application's deployments, provider settings or key custody.

## Included changes and decisions

- Central cryptography standard with eight requirements, native hybrid TLS profile, distinct KEM/signature/symmetric roles, per-hop threat/evidence coverage, key lifecycle, crypto-agility and finite compatibility exceptions.
- Versioned inventory schema, explicitly synthetic example and Python-standard-library consistency validator. `CONSISTENT_INVENTORY` is not a security PASS. The tool does not fetch evidence, attest its truth, discover inventory completeness or contact any endpoint.
- Native Node TLS/OpenSSL references. Strict `X25519MLKEM768` defaults; authenticated, explicit per-peer classical fallback only through a dated exception. Preserve actual secure contexts, stronger identity/pinning checks and pool/session expiry handling when integrating the example.
- Plan/Auto/Secure/Check/Upgrade/Preflight, technical stack, tenant/database, testing/UAT, Help and active agent/skill/native routing. Post-Upgrade Auto consent, explicit UAT and actual provider/owner controls remain effective.
- Seven new distributed paths, 157 total unique manifest mappings; canonical and installed layouts are checked. The scoped local runner manifest is canonical test material, not a downstream test mandate.

Unknown Railway edge support remains unverified. A protected browser-to-edge hop is not evidence for origin/database hops; hybrid key establishment does not establish post-quantum certificate authentication. FIPS algorithm standardization is not FIPS 140 module validation. Algorithm parameter choices are PHDK profile decisions, not universal NIST mandates. Current primary references are linked in `PHDK_CRYPTOGRAPHY_STANDARD.md`; capability claims were reviewed against the official sources.

## Actual validation

The inspected synchronous local profile ran through the existing runner:

```sh
python3 scripts/phdk_test_runner.py --root . --manifest tests/cryptography.local.json --profile local --max-seconds 120
```

Result: **6/6 checks PASS, 46/46 individual cases**, no failures or skipped cases. Runner elapsed time: 4.23 seconds. Its captured Git SHA is the baseline above because the tests ran against the uncommitted candidate worktree, not an already-published candidate commit.

| Check | Cases | Result / scope |
|---|---:|---|
| Inventory validator | 21 | Malformed/duplicate/oversized inputs, purpose/algorithm mismatches, false PQC claims, wrong/stale revisions, dates, unsupported/unknown exceptions and truthful output. |
| Canonical and installed distribution | 8 | Version/manifest coherence, Python budget, missing dependency, native managed routing and existing policy regressions. |
| Native TLS profile | 4 | Native context accepts strict group; explicit fallback; malformed/expired/due-today exceptions rejected; authentication retained. No handshake. |
| Node policy | 3 | Existing Node 26 default and scoped major-version migration preserved. |
| Upgrade consent | 5 | Existing post-Upgrade Auto authorization preserved. |
| Database boundary | 5 | Existing diagnostic/test/provider boundaries preserved. |

Environment: Python 3.12.16; Node v24.22.3; OpenSSL CLI 3.5.9. The local runtime accepted the hybrid TLS options. This is not a Node 26 deployment test or a negotiated connection. The source policy still requires the existing supported runtime baseline when adopted.

Additional source review: JSON Schema Draft 2020-12 was checked with the already-installed `jsonschema` library against five positive and five negative structural cases; the shipped validator has no dependency on that library. Independent reviews covered protocol facts, reference integration, lifecycle/state semantics and exception expiry. `review_by` is exclusive UTC; a deadline today is already expired. Negative effective observations remain referenced under a gap, and managed-provider evidence does not imply ownership of provider code.

The synthetic inventory reports one `PQC_IMPLEMENTED`, one `UNVERIFIED`, one `NOT_APPLICABLE`, and zero `PQC_VERIFIED`. It does not represent a deployed product. Static coherence reports `PASS: v4.4.0, 157 manifest mappings (static only)`.

Final source checks: all 31 added relative Markdown file/anchor references resolve; `git diff --check` passes. Canonical coherence passed again after the final documentation corrections.

## Publication and limits

Use the versioned commit `v4.4.0 feat(crypto): require supported post-quantum protection`, push the scoped branch, create and merge its normal PR, and independently read remote main/version/tree before declaring delivery. No configured `core.hooksPath` or active local hooks were found; no hook was disabled. Git identity is the existing Codex identity. Actual GitHub controls still govern publication.

Open PRs #36, #74 and #76 remain outside this task. The older encryption/KMS PR is not merged or used to impose a universal new KMS/provider requirement. No release tag, new CI/job/service, live TLS/database probe, application/UAT test, provider change, key operation, billing change or downstream rollout is part of this release.

AI authorship: 100% of newly authored prose/code in this change was produced by AI agents and reviewed against repository evidence and primary sources. The AI-authorship percentage of pre-existing and external sources is not reliably measurable; no percentage is claimed for them.
