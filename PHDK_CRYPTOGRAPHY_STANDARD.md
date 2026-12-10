## Security coverage and truthful closure (v5.0.0)

Map every existing inventory boundary to the shared completion coverage. Investigate both peers and alternatives before claiming no compatible change; UNVERIFIED is not a compatibility exception. Known authorized gaps remain unfinished even when UAT is deferred. Follow [Secure coverage](PHDK_SECURE.md#evidence-bounded-security-completion-v500) and [completion evidence v2](PHDK_COMPLETION_GATE.md#security-coverage-contract-v2).

# PHDK Cryptography Standard

## Contract — Post-Quantum by Default, Compatibility by Exception

Applicable new implementations **MUST implement** standardized, maintained and interoperable post-quantum cryptography (PQC) through supported native protocols and libraries. An inventory, a migration plan or an available algorithm is not implementation. Prefer **TLS 1.3 with X25519MLKEM768** for authenticated transport key establishment when the actual endpoints support it. Within an existing authorized development goal, implement compatible repository-owned improvements instead of indefinitely recording readiness.

This is a cross-cutting security contract used by Plan, Auto, Secure, Check and the existing Stack Security Review. It adds no command, lifecycle stage, service, paid scanner, scheduler or background agent. Publishing this standard does not migrate downstream products. Existing products adopt source changes only within their current owner-authorized scope; major runtime/protocol migrations, key-custody changes, provider configuration and risk acceptance retain their existing approval boundaries. A supported and applicable missing implementation remains a documented gap even when its remediation is outside the current task.

Use [EXECUTION_SCOPE.md](EXECUTION_SCOPE.md), [PHDK_SECURE.md](PHDK_SECURE.md), [PHDK_TENANT_RISK_STANDARD.md](PHDK_TENANT_RISK_STANDARD.md) and [PHDK_TEST_AUTOMATION_STANDARD.md](PHDK_TEST_AUTOMATION_STANDARD.md). This contract does not grant live probes or UAT. Preserve actual owner, host, hook and security controls. The existing explicit post-Upgrade Auto consent is unchanged.

## Contents

- [Requirements](#requirements)
- [Algorithm and protocol profile](#algorithm-and-protocol-profile)
- [Applicability and risk](#applicability-and-risk)
- [One inventory, separate boundaries](#one-inventory-separate-boundaries)
- [Evidence and statuses](#evidence-and-statuses)
- [Exceptions and fallback](#exceptions-and-fallback)
- [Key custody and crypto-agility](#key-custody-and-crypto-agility)
- [Implementation and verification](#implementation-and-verification)
- [Distribution and sources](#distribution-and-sources)

## Requirements

| ID | Required outcome | Review evidence |
|---|---|---|
| CRYPTO-001 | Inventory relevant cryptographic uses and every termination boundary. | One project-owned, secret-free record with source revision, environment, owner and evidence references. |
| CRYPTO-002 | Prioritize confidentiality lifetime, capture exposure, authenticity lifetime and migration lead time. | Threat/risk rationale and next action; long-lived sensitive data gets priority without predicting a quantum-computer arrival date. |
| CRYPTO-003 | Preserve crypto-agility with approved native interfaces, algorithm/key identifiers and recoverable migrations. | Versioned formats, bounded allowlists, compatibility and rollback decisions. |
| CRYPTO-004 | Implement the applicable supported PQC profile, keeping each primitive in its proper role. | Source/configuration plus effective, purpose-specific evidence when available. |
| CRYPTO-005 | Manage key generation, custody, access, rotation, retirement and recovery. | Existing approved custody design, key identifiers and retention/rotation procedure; no secret material. |
| CRYPTO-006 | Preserve authentication and make compatibility fallback explicit. | Per-boundary fallback decision, compatibility evidence, expiry/review and remediation. |
| CRYPTO-007 | Distinguish configured capability from negotiated/runtime protection. | Per-boundary status with environment, revision, date, algorithm and evidence source. |
| CRYPTO-008 | Keep exceptions finite, owned and reviewed on material change. | Demonstrated constraint, owner, reason, evidence, review date and next action. |

## Algorithm and protocol profile

| Purpose | PHDK default where applicable | Constraints |
|---|---|---|
| TLS transport key establishment | TLS 1.3, **X25519MLKEM768** through the native TLS stack | Prefer the hybrid group; a strict group-only configuration requires supported peers. Classical compatibility is scoped below. Other standardized hybrid profiles need a documented compatibility/compliance reason. |
| Application key establishment | **ML-KEM-768**, FIPS 203, inside a supported reviewed protocol | A KEM establishes a shared secret; it does not directly encrypt files or authenticate a peer. Use the protocol's KDF, authentication and AEAD; do not invent a combiner or wire format. |
| Application signatures | **ML-DSA-65**, FIPS 204, when signer, verifier and format support it | Keep verification/key-distribution/interoperability explicit. Do not replace an OAuth, JWT, certificate or signature format merely because a runtime exposes the primitive. |
| Alternative signatures | **SLH-DSA**, FIPS 205, when justified | Select an explicit parameter set, consider size/latency and verify protocol support. Not a mandatory duplicate signature layer. |
| Authenticated data encryption | **AES-256-GCM** for new application encryption when required | Unique nonce per key, correct tag verification and authenticated context. Preserve other approved secure AEADs in existing protocols; TLS cipher choice is separate from its key-exchange group. |
| Local password hashing | **Argon2id** when the application manages passwords | Use maintained library guidance and appropriate parameters. Password hashing is not encryption or a PQC exchange; OAuth-only apps do not acquire password storage. |
| Hashes/KDFs | Supported protocol choices, e.g. SHA-256/SHA-384 and HKDF | Assess the actual security purpose. Do not mass-replace hashes or derive keys with a custom construction. |

The 768/65 parameter choices are **PHDK profile decisions**, not universal NIST mandates. Use the patched, supported Node line required by `technical_stack.md` (installed as `TECHNICAL_STACK.md`) and the [Stack Security Review](PHDK_SECURE.md#stack-security-review) and verify the exact linked crypto library and protocol capabilities. OpenSSL 3.5 documents the hybrid groups; a version floor alone does not prove an enabled provider, a particular binary's support, or a negotiated connection. Avoid experimental third-party crypto when a maintained native implementation solves the requirement.

**Hybrid key establishment and post-quantum authentication are separate properties.** A TLS connection using X25519MLKEM768 with a classical certificate can protect recorded-session confidentiality against the quantum key-recovery threat while still relying on classical signatures for authentication. Record those scopes separately. `TLS_AES_256_GCM_SHA384`, TLS 1.3, a certificate, a build success or a library's supported-algorithm list does not prove PQC key establishment.

Implementations of FIPS 203/204/205 algorithms are not automatically **FIPS 140 validated modules**. Where a project actually requires that validation, verify the exact module certificate, version, configuration and approved operating mode independently. Do not claim regulatory compliance from algorithm names.

## Applicability and risk

Plan identifies the protected information, expected confidentiality period, signature validity period, exposure to recording, impact of disclosure/forgery, dependency lifetimes and replacement effort. Prioritize long-lived confidential data and hard-to-replace trust roots. Public content may have low confidentiality impact while its updates and authentication still need integrity protection. Do not equate industry labels with a universal risk tier.

Evaluate the **actual use**, including browser-to-edge, edge-to-origin, service-to-service, application-to-database, outbound APIs, key wrapping, backups and signatures. Do not add field encryption, JWT, passwords, a KMS or a new proxy to a product solely to satisfy an inventory. Existing tenancy/isolation/authentication requirements remain independent.

Symmetric encryption/password hashing can be `NOT_APPLICABLE` **to the asymmetric PQC transition** with a rationale; this never exempts them from their ordinary security controls. AES-256 storage can still depend on a quantum-vulnerable RSA-wrapped data key. Inventory that key-protection boundary separately. Re-encrypting or rewrapping a current copy cannot retroactively protect ciphertext or wrapped keys already captured by an adversary.

## One inventory, separate boundaries

Maintain one project-owned inventory, for example `docs/security/cryptography-inventory.v1.json`, linked from the existing security report and documentation index. Reuse it in the Stack Security Review, Plan, Secure and Check. Do not create a competing report per command or overwrite it as vendored PHDK content. Existing equivalent records may be mapped to this contract without a bulk documentation migration.

The [v1 schema](schemas/cryptography-inventory.v1.schema.json) and [synthetic example](examples/cryptography/inventory.example.json) define the machine-readable record. Top-level fields identify the project, source `repository_sha`, `reviewed_at` and boundaries. Each boundary records its purpose, scope, environment, observed `deployed_revision` (or null), data class/confidentiality lifetime, owner, support evidence, current/target algorithm and status. Implementation, verification, exception, next action and inapplicability fields carry the applicable evidence. Source and deployed revisions may legitimately differ; assess them separately. For a managed boundary, `implementation.source` may reference reviewed provider configuration retained by the project; `repository_sha` identifies that project-owned evidence/configuration revision, not ownership of the provider's source code.

Do not include private keys, passwords, tokens, connection strings, TLS session secrets, plaintext data or customer traffic. Use redacted references; review even internal hostnames and tenant identifiers before public publication. Documentation from a supplier is capability evidence, not an observation of every customer's deployment.

| Boundary | Required interpretation |
|---|---|
| Browser → public edge | The edge terminates TLS. The application's Node configuration cannot set the edge's negotiated group. Client/browser support also matters. |
| Edge → origin application | A distinct leg with its own transport/identity and encryption evidence. Do not infer it from public HTTPS. |
| Application → PostgreSQL | Assess server version, linked OpenSSL, configured groups, actual driver TLS options and certificate/hostname verification. A PostgreSQL version or private network is insufficient. |
| Application → external service | Assess the client actually used by that SDK/agent and the remote peer; configuring one client does not configure every library. |
| Storage, backups, key custody | Inspect the encryption and key-protection chain without reading secret values or creating/rotating/restoring provider resources. |
| Signatures/trust chains | Record signer, verifier, format and trust distribution separately from confidentiality. |

Refresh only changed/stale evidence after configuration, dependency, peer policy, deployment or relevant advisory changes. Reuse unchanged evidence within a run. The inventory is scoped coverage, not a claim that every external dependency has been discovered.

## Evidence and statuses

| Status | Meaning and minimum evidence |
|---|---|
| `PQC_VERIFIED` | Effective PQC for the **named purpose and boundary**: matching observed algorithm, peer identity/authentication as applicable, environment, deployed revision, observation date and retained authorized evidence. Never infer another hop or PQ authentication. |
| `PQC_IMPLEMENTED` | Applicable PQC source/configuration is present with a matching source revision, but effective deployed protection is not established. |
| `PQC_EXCEPTION` | A demonstrated compatibility constraint has an owned, evidence-backed, finite exception and remediation. This is disclosed residual risk, not PQC protection. |
| `PQC_GAP` | Applicable supported protection is missing or contradicted by effective evidence. Preserve owner/scope limits on remediation. |
| `UNVERIFIED` | Support, implementation or effective evidence is insufficient. Unknown supplier support is not a proven exception. |
| `NOT_APPLICABLE` | The specific transition requirement does not apply, with a concrete rationale. Never use this to hide missing required functionality. |

The v1 `verification` object is reserved for positive evidence supporting `PQC_VERIFIED`. Preserve negative observations for `PQC_GAP` in redacted `support_evidence` references and the existing security report, with observed algorithm, date, environment and deployed revision; keep the actual `current_algorithm` and a concrete `next_action` in the inventory. Do not discard a failed observation merely because it cannot populate the positive verification object.

Record the negotiated TLS group, not just protocol/cipher, for each observed handshake scope. Session resumption and mixed client populations require honest coverage: a resumed connection alone is not proof of a fresh hybrid exchange, and one modern client does not prove all clients use PQC. If a native API does not expose the selected group reliably, retain `UNVERIFIED`/`PQC_IMPLEMENTED` and use an existing authorized provider report or separately authorized verification; do not invent a metric or log TLS secrets.

An offline inventory validator checks consistency of **declared evidence** only. It cannot attest source authenticity, fetch proof, establish that a deployment is still unchanged, or certify cryptography. Even a valid inventory may contain gaps and unknowns. Keep Secure/Check's existing risk and release decisions separate; absence of optional UAT does not itself block source delivery. Confirmed missing in-scope implementation is not resolved by marking UAT deferred.

## Exceptions and fallback

Use a demonstrated interoperability or implementation constraint, not preference or convenience, to justify an exception. Record the affected boundary, owner, reason, supporting evidence, secure fallback, review date and concrete remediation. `UNSUPPORTED` requires evidence; missing provider documentation stays `UNKNOWN`. `review_by` is an exclusive UTC date: an exception due today already requires reassessment. Reassess at that date or material stack/peer change, whichever comes first; an expired exception cannot silently renew itself.

For a required PQC connection, fail closed if the native group is unavailable or negotiation cannot satisfy that policy. Do not catch a handshake error and automatically retry with weaker groups. Where continued classical interoperability is approved, configure a bounded fallback policy for that peer and record that classical sessions are **not PQC-protected**. Prefer observable native defaults when they implement the intended policy; avoid global option overrides that unintentionally remove PQC or disrupt unrelated clients.

Never disable certificate/hostname verification, reduce security levels, accept all signatures, permit plaintext or override tenant controls to make PQC work. A `rejectUnauthorized: false` workaround is forbidden. libpq's `verify-full` verifies hostname and chain; other PostgreSQL drivers need their own equivalent configuration. Neither `sslmode=require` nor a network tunnel alone proves that full identity check.

For Railway, official edge documentation establishes TLS termination, but support for a particular PQ group remains **UNKNOWN until evidenced** for the identified service. Evaluate origin/private-network/database legs separately. If the provider prevents the required protection, prepare an evidence-backed configuration/provider alternative within the owner's decision process. Do not silently add Cloudflare, a proxy, an additional TLS terminator, new spend or public DB exposure.

## Key custody and crypto-agility

Use the existing approved secret/key-management path, least privilege and separation of data from key custody proportional to risk. Generate keys through maintained cryptographic APIs and secure randomness. Do not embed keys in source, examples, logs or public variables. A requirement for stronger custody is a scoped architecture decision, not permission to create a KMS, paid provider or new credentials.

For application-level AEAD, ensure nonce uniqueness per key and fail authentication before using plaintext. Bind appropriate immutable context (such as tenant, record and purpose) as authenticated data without replacing server-side authorization. Use a reviewed envelope format with version, algorithm and key identifier; allow only approved algorithms and reject unknown versions. Do not let a request/ciphertext select arbitrary crypto or silently fall back on decryption failure.

Plan rotation and retirement with key IDs, bounded dual-read/new-write compatibility where needed, reference tracking and recoverable migration. Retain old decryption/verification capabilities only for the required retention window; ensure a rollback can read newly written data before any cutover. Rewrapping keys and re-encrypting payloads have different costs and guarantees. A compromised key may require payload re-encryption and incident response. Never discard the last key needed for retained data or claim a backup/restore was exercised from a source review.

Crypto-agility uses existing library interfaces and configuration with controlled allowlists. It does not require a new generic cryptographic framework, custom hybrid secret concatenation, ad-hoc dual-signature acceptance, or a blanket rewrite of OAuth/JWT/certificates. Use provider/protocol migration support when interoperability is evidenced.

## Implementation and verification

1. **Plan:** establish applicability and per-hop responsibility, select supported native implementations, classify risk and compatibility, and link the shared inventory. A known supported in-scope implementation goes into the current milestone, not an unowned future preparation phase.
2. **Auto/implementation:** implement compatible repository-owned configuration and key-lifecycle changes under current authorization. A separately required provider or breaking migration gets a concrete proposal; continue independent authorized work. Reuse the [reference configurations](examples/cryptography/README.md) after checking their assumptions.
3. **Secure/Check:** inspect source, exact runtime/provider facts and evidence. Update existing reports with the six statuses. Bare Upgrade/Check remains read-only; neither activates Auto, installs dependencies, probes endpoints or accepts risk.
4. **Local verification:** run inspected, bounded offline contract tests through the existing runner. Test configuration, rejected fallback, expiry, malformed/stale evidence and relevant key-rotation/format rules. Do not build a new crypto implementation to test an external standard.
5. **Effective evidence:** review existing authorized observations, or validate deployed negotiation/interoperability only within separately authorized scope under existing UAT/diagnostic rules. Record group/peer, actual source/build/deployed identifiers, date and coverage. A standards release, configuration example or local context-construction test proves no deployed connection.
6. **Delivery:** distribute policy/schema/examples/validator coherently, version and verify canonical and installed layouts, then publish through the normal PR route. Report source publication independently of downstream adoption, runtime protection and UAT.

Validate a project-owned record (canonical checkout shown):

```sh
python3 scripts/phdk_crypto_validate.py docs/security/cryptography-inventory.v1.json
```

The synthetic fixture uses a fixed review date; the `--as-of` option exists for reproducible offline tests, not to backdate a real review. The helper is local/read-only and has no live-probe option. Record unresolved evidence and retain the existing risk-based Secure gates. Missing PQC does not automatically mean a Critical finding; severity follows actual exposure, impact, compatibility and the accepted policy for that boundary.

## Distribution and sources

Vendor this standard, schema, validator and reference files exactly once. Keep routing in Plan/Auto/Secure/Check/Upgrade/Preflight, stack, tenancy/DB, testing/UAT and managed agent/skill/native instructions aligned. The standard is implementation-oriented; reference configuration is reusable source, not a deployed module or portfolio-wide rollout.

Primary references checked on **2026-12-05**; recheck support/security notices at implementation time:

- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final), [FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final).
- [IETF hybrid TLS key agreement](https://www.rfc-editor.org/info/rfc10024/).
- [Node TLS](https://nodejs.org/api/tls.html), [Node crypto](https://nodejs.org/api/crypto.html), [OpenSSL 3.5 group configuration](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/), [OpenSSL FIPS module requirements](https://docs.openssl.org/3.5/man7/fips_module/).
- [Railway edge architecture](https://docs.railway.com/networking/edge-networking), [public networking specifications](https://docs.railway.com/networking/public-networking/specs-and-limits), [private networking](https://docs.railway.com/networking/private-networking/how-it-works).
- [PostgreSQL 18 TLS configuration](https://www.postgresql.org/docs/18/runtime-config-connection.html), [libpq TLS verification](https://www.postgresql.org/docs/current/libpq-ssl.html).

These references establish algorithm/protocol capabilities and limitations; none proves a downstream deployment is protected. Source AI-authorship percentages are not reliably verifiable and must not be invented.
