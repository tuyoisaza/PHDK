---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: 524fb49495acc395394d6f87a763ac69b298becc
observed_at_utc: 2026-12-10T07:23:47.160Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: node, declared: ">=24.22.3 <25", resolved: "24.22.3", deployed: UNVERIFIED}
  frameworks:
    - {name: Next.js, resolved: "15.5.28", deployed: UNVERIFIED}
    - {name: NestJS, resolved: "11.2.1", deployed: UNVERIFIED}
  package_managers:
    - {name: pnpm, resolved: "11.0.9"}
  data_engines:
    - {name: PostgreSQL, declared: "18", deployed: UNVERIFIED}
  images:
    - {name: "ghcr.io/railwayapp-templates/postgres-ssl:18", digest: UNVERIFIED}
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-10T07:23:47.160Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/201
  findings: {critical: 4, high: 7, medium: 19, low: 1}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.52.0 adopted PHDK 5.1.0. The findings above count the full lockfile audit. The production-only dependency audit reported one high finding in minimatch and seven moderate findings in Next.js, glob and minimatch. Exposure at runtime is unverified.

Railway reported the API, web and PostgreSQL services sleeping. The database image tag identifies major version 18. The effective database patch, image digests, production Node version, and deployed native library versions are unverified. Source review identified AES-256-GCM for stored secrets and scrypt for passwords. Effective TLS and key management in production are unverified. UAT was not run.
