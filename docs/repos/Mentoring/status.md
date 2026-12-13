---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: b186c913fe346b1a256eb255455d4acd5e4a8024
observed_at_utc: 2026-12-13T01:11:50.059Z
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
  reviewed_at_utc: 2026-12-13T01:11:50.059Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/203
  findings: {critical: 3, high: 1, medium: 10, low: 1}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.52.2 passed production dependency audit with zero advisories. Full audit counts above reflect development tooling including Vitest 2, Tinypool, Vite, esbuild and the Vitest mocker. Major migration pending owner decision. Production builds and 12 type checks passed. Runtime, image digests, database patch, TLS and key management remain unverified. UAT deferred.
