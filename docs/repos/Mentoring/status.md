---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: 641bc10522c6517bddd7e266a87897b384cf4d80
observed_at_utc: 2026-12-31T15:25:40.1497156Z
phdk_version: 5.2.0
phdk_canonical_version: 5.2.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: node, declared: ">=26.15.1 <27", resolved: "26.15.1", deployed: UNVERIFIED}
  frameworks:
    - {name: Next.js, resolved: "15.5.31", deployed: UNVERIFIED}
    - {name: NestJS, resolved: "11.2.1", deployed: UNVERIFIED}
  package_managers:
    - {name: pnpm, resolved: "11.0.9"}
  data_engines:
    - {name: PostgreSQL, declared: "18", deployed: UNVERIFIED}
  images:
    - {name: "ghcr.io/railwayapp-templates/postgres-ssl:18", digest: UNVERIFIED}
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-31T15:25:40.1497156Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/340
  findings: {critical: 0, high: 0, medium: 0, low: 0}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.155.2 patched the Node floor and manual CI pin, Next and transitive packages. Full and production pnpm audits reported zero known advisories. Counts reflect the reviewed source only. Frozen installation, lint, type checks, build and ten isolated checks passed. PostgreSQL and image declarations are historical. Deployed runtime, native binaries, image digests, TLS and key custody remain unverified. UAT was not run.
