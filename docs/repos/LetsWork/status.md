---
repository: tuyoisaza/LetsWork
repository_url: https://github.com/tuyoisaza/LetsWork
default_branch: main
observed_repository_sha: 12c81f26ae0fa792567e9aab3bc3ced53f83f074
observed_at_utc: 2026-12-10T07:13:01Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: Node.js, declared: ">=24.22.2", resolved: 24.20.0, deployed: UNVERIFIED}
  frameworks: [Next.js 16.4.1, NestJS 12.1.2]
  package_managers: [pnpm 11.25.0]
  data_engines: [PostgreSQL (server patch unverified)]
  images: [Node 24.22.2 bookworm-slim pinned by digest for web/API/scanner]
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-10T07:13:01Z
  evidence: Fresh full and production pnpm audits, Node release index, service Dockerfiles, lockfile, crypto source and public version endpoint.
  findings: {critical: 1, high: 2, medium: 10, low: 1}
central_status_source: PHDK
---

LetsWork 0.59.24 was published in [PR 264](https://github.com/tuyoisaza/LetsWork/pull/264). The version endpoint still served 0.59.23 at c86ff0c9 when checked.

- Production dependency audit reported eight moderate and one low. The full audit includes a critical and two high cross-spawn findings. Audit remediation targets include Next 16.4.5, fast-xml-parser 5.12.1, cross-spawn 7.1.1 and minimatch 11.0.8. Compatibility and regenerated lockfile need validation.
- Node lists 24.24.0 as a security release. Repository images pin 24.22.2. Local Node 24.20.0 is below the declared floor. Scanner declares ClamAV 1.4.6. Image package vulnerability coverage and effective deployed versions remain unverified.
- PostgreSQL server patch, negotiated transport, backup and recovery evidence remain unverified. Source uses Argon2 for passwords and AES-256-GCM for media. Native binary and deployed TLS configuration need separate evidence.
- UAT NOT RUN.
