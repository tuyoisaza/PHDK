---
repository: tuyoisaza/keledon
repository_url: https://github.com/tuyoisaza/keledon
default_branch: main
observed_repository_sha: b84f68ddfa463d949bf183a64ff687300a147098
observed_at_utc: 2026-12-10T05:51:16.637892+00:00
phdk_version: 5.0.0
phdk_canonical_version: 5.0.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=24.22.1 <25; Docker pins 24.22.1"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  frameworks:
    - "Locks: Nest 11.1.24, Prisma 5.22.0, React 19.2.3, Vite 7.3.7, Electron 44.9.3"
    - "Legacy RBAC: Nest 10.4.22"
  package_managers:
    - "npm lock format 3; build/deployed npm version UNVERIFIED"
  data_engines:
    - "PostgreSQL and Qdrant server versions UNVERIFIED"
  images:
    - "Source node:24.22.1-slim/alpine/bookworm and nginx:alpine; digests UNVERIFIED"
stack_review:
  status: FINDINGS
  reviewed_at_utc: 2026-12-10T05:51:16.637892+00:00
  evidence: https://github.com/tuyoisaza/keledon/blob/b84f68ddfa463d949bf183a64ff687300a147098/docs/evidence/phdk-upgrade-security-review.v1.md
  findings:
    critical: 5
    high: 62
    medium: 34
    low: 10
central_status_source: PHDK
---

PHDK 5.0.0 standards merged in PR #301. Product remains 5.9.2. Review coverage PARTIAL: nine tracked nonhistorical locks queried via npm metadata-only bulk advisory endpoint. Counts above are unique returned advisory candidates, not confirmed reachable application vulnerabilities; Node high findings are additional. Per-version and dev/runtime applicability remains to assess. Node 24.22.1 is below the official 2026-12-09 security floor 24.24.0. No product remediation or security clearance claimed.

Build OS/native binaries, effective database engines, crypto peer negotiation and deployed revision remain UNVERIFIED. No application tests/build/lint, UAT or provider writes. UAT NOT RUN; owner opt-in. Source-derived versions must not be read as deployment evidence.
