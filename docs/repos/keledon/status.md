---
repository: tuyoisaza/keledon
repository_url: https://github.com/tuyoisaza/keledon
default_branch: main
observed_repository_sha: ceb577338c5058c28d6ba7cfd54fce5f20880184
observed_at_utc: 2026-12-10T06:09:01.231728+00:00
phdk_version: 5.0.0
phdk_canonical_version: 5.0.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=24.24.0 <25; main Docker pins 24.24.0"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  frameworks:
    - "Locks: API Nest11.1.24, Cloud Nest11.2.12, Prisma5.22.0, Electron44.12.2"
    - "Legacy RBAC Nest10.4.22; auxiliary Fastify4 ranges without locks"
  package_managers:
    - "npm lock format3; metadata host npm10.9.8, build/deployed UNVERIFIED"
  data_engines:
    - "Provider image declarations: PostgreSQL18, floating Qdrant, Speaches0.9.0-rc.3-cpu; actual server revisions UNVERIFIED"
  images:
    - "Node24.24.0 slim/alpine; floating nginx:alpine/Python3.11-slim; digests UNVERIFIED"
stack_review:
  status: FINDINGS
  reviewed_at_utc: 2026-12-10T06:09:01.231728+00:00
  evidence: https://github.com/tuyoisaza/keledon/blob/ceb577338c5058c28d6ba7cfd54fce5f20880184/docs/phdk/lifecycle/20261209-security-maintenance/SECURITY_REPORT.md
  findings:
    critical: 0
    high: 22
    medium: 10
    low: 1
central_status_source: PHDK
---

Product5.9.4 published through PR302/303. Compatible Node/ws/cross-spawn maintenance and GCM nonce/tag validation delivered; immutable API/Web version metadata implemented. Counts are unique returned advisory candidates across nine locks, not confirmed reachable vulnerabilities. High tar7 Browser build tooling and tmp0.0.33 legacy tooling findings remain; no installer published. Coverage PARTIAL, security GAPS_FOUND; six categories assessed with unresolved native/auxiliary/OS evidence.

One cryptographic inventory contains28 boundaries:23 UNVERIFIED,5 asymmetric-PQC N/A; no effective PQC claim or invented exception. Toolchain/runtime major migration, key/data migration and provider changes require separate scope. Main source delivery is verified; bounded Web/API version GETs both returned403, deployment UNVERIFIED. No local application tests/build/lint or UAT. UAT NOT RUN.
