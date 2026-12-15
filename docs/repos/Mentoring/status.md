---
repository: tuyoisaza/Mentoring
repository_url: https://github.com/tuyoisaza/Mentoring
default_branch: main
observed_repository_sha: bbaf1beab8cea21a5337bd3087f457e3606c3426
observed_at_utc: 2026-12-15T03:57:29.071Z
phdk_version: 5.1.2
phdk_canonical_version: 5.1.2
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
  reviewed_at_utc: 2026-12-15T03:57:29.071Z
  evidence: https://github.com/tuyoisaza/Mentoring/pull/206
  findings: {critical: 0, high: 0, medium: 0, low: 0}
uleds_status: IMPLEMENTED_SOURCE
central_status_source: PHDK
---

Mentoring 1.52.3 adopted PHDK 5.1.2. Full and production pnpm audits reported zero known vulnerabilities. Build and type checks passed on Node 26.15.0. Railway reported the API, web and PostgreSQL services sleeping. Exact deployed runtime, native libraries, image digests and database patch remain unverified. Source uses AES-256-GCM and scrypt. Effective TLS and key management remain unverified. UAT was not run.
