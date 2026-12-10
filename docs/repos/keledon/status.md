---
repository: tuyoisaza/keledon
repository_url: https://github.com/tuyoisaza/keledon
default_branch: main
observed_repository_sha: 1d0eb62d04aed9e884b51f5f6afc87f37719a9fa
observed_at_utc: 2026-12-10T07:25:52.569309+00:00
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.15.0 <27; Docker pins26.15.0; Debian Bookworm retained"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  frameworks:
    - "Locks: API Nest11.1.24, Cloud Nest11.2.12, Prisma5.22.0, Electron44.12.2"
    - "RBAC Nest11.2.12/Jest30.5.2; AutoBrowse Fastify5.12.8 with locks"
  package_managers:
    - "npm lock format3; metadata host npm10.9.8, build/deployed UNVERIFIED"
  data_engines:
    - "Provider image declarations: PostgreSQL18, floating Qdrant, Speaches0.9.0-rc.3-cpu; actual server revisions UNVERIFIED"
  images:
    - "Node26.15.0 bookworm/bookworm-slim/alpine; floating nginx:alpine/Python3.11-slim; digests UNVERIFIED"
stack_review:
  status: FINDINGS
  reviewed_at_utc: 2026-12-10T07:25:52.569328+00:00
  evidence: https://github.com/tuyoisaza/keledon/blob/1d0eb62d04aed9e884b51f5f6afc87f37719a9fa/docs/phdk/lifecycle/20261209-security-maintenance/SESSION_03_REVIEW.md
  findings:
    critical: 0
    high: 0
    medium: 5
    low: 0
central_status_source: PHDK
---

PHDK5.1.0 CURRENT. Product5.10.0 source published through KELEDON PR308 (Node26.15.0 and Google strict hybrid TLS), with cumulative state evidence PR309 and owner main-only decision PR310. Owner explicitly approved Node migration. Static12-lock engine/metadata review, changed TypeScript parse, documentation/inventory consistency and source delivery gate PASS. No local application tests/build/lint/typecheck or UAT.

Original security goal remains PARTIALLY_DELIVERED: SEC01/03/04 delivered, SEC02 still incomplete. One28-boundary inventory now has1 PQC_IMPLEMENTED (API/Cloud Google text generation),0 PQC_VERIFIED,22 UNVERIFIED and5 asymmetric N/A. TLS1.3/X25519MLKEM768 uses native certificate validation with no classical fallback. No claim of PQ certificate signatures, other-hop coverage or actual negotiation. Source: https://github.com/tuyoisaza/keledon/pull/308 and docs/phdk/lifecycle/20261209-security-maintenance/SESSION_03_REVIEW.md.

Dependency resolutions unchanged from fresh upgrade query: five unique moderate advisory candidates, no returned High/Critical; not a security certification. Pending moderate major decisions, Python/image/model provenance and peer/key investigations remain visible. STACK_REVIEW_COVERAGE=PARTIAL; STACK_SECURITY_STATUS=GAPS_FOUND.

Bounded API/Web /health/version readbacks returned403. Railway metadata shows old REMOVED/FAILED records, no current source deployment proven. Owner instructed main-only publication and Railway autodeploy; manual recovery declined. No provider/configuration/key/data write, new service or spending operation executed. Deployed Node/product/PQC remain UNVERIFIED.
