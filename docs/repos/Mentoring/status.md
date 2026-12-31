---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: 51bcda1a0139d87b7a19b5ace0bd098c70cfa8a5
observed_at_utc: 2026-12-31T15:11:01.2395555Z
phdk_version: 5.2.0
phdk_canonical_version: 5.2.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: node, declared: ">=26.15.0 <27", resolved: "26.15.1", deployed: UNVERIFIED}
  frameworks:
    - {name: Next.js, resolved: "15.5.29", deployed: UNVERIFIED}
    - {name: NestJS, resolved: "11.2.1", deployed: UNVERIFIED}
  package_managers:
    - {name: pnpm, resolved: "11.0.9"}
  data_engines:
    - {name: PostgreSQL, declared: "18", deployed: UNVERIFIED}
  images:
    - {name: "ghcr.io/railwayapp-templates/postgres-ssl:18", digest: UNVERIFIED}
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-31T15:11:01.2395555Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/339
  findings: {critical: 1, high: 1, medium: 9, low: 1}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.155.1 adopted PHDK 5.2.0. STACK_SECURITY_STATUS FINDINGS. CI and .node-version pin Node 26.15.0 affected by the December 17 Node advisory. Local checks used 26.15.1. Counts combine one runtime issue with pnpm audit entries. The high js-yaml finding was absent from the production filter. Postgres and image declarations are from prior inventory. Runtime deployment, native binaries, image digests, TLS, key management and agent host trust remain unverified. UAT was not run.
