---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: 08fe64457010f15f44b6d3cdcf0db90cf081f66e
observed_at_utc: 2026-12-13T14:20:57.584Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: node, declared: ">=26.15.0 <27", resolved: "26.15.0", deployed: UNVERIFIED}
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
  reviewed_at_utc: 2026-12-13T14:20:57.584Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/204
  findings: {critical: 0, high: 0, medium: 0, low: 0}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.52.3 passed both full and production pnpm audits on merged main. Vitest and coverage 5.1.2, Vite 8.4.2 and the scoped esbuild update resolved the remaining 15 advisories. Peer checks, 12 type checks and production builds passed. Runtime, image digests, database patch, TLS and key management remain unverified. Behavioral tests and UAT were not run.
