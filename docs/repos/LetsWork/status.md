---
repository: tuyoisaza/LetsWork
repository_url: https://github.com/tuyoisaza/LetsWork
default_branch: main
observed_repository_sha: d5c396c7c01c18308eab3f86d58caf6c6bea490b
observed_at_utc: 2026-12-10T07:42:08Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: Node.js, declared: ">=26.15.0", resolved: 26.15.0, deployed: UNVERIFIED}
  frameworks: [Next.js 16.4.6, NestJS 12.1.2]
  package_managers: [pnpm 11.25.0]
  data_engines: [PostgreSQL (server patch unverified)]
  images: [Node 26.15.0 bookworm-slim pinned by digest for web/API/scanner]
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-10T07:42:08Z
  evidence: Fresh full and production pnpm audits, Node release index, service Dockerfiles, lockfile, crypto source and public version endpoint.
  findings: {critical: 0, high: 0, medium: 0, low: 0}
central_status_source: PHDK
---

LetsWork 0.60.0 merged in [PR 266](https://github.com/tuyoisaza/LetsWork/pull/266). Web, API and scanner pin Node 26.15.0 by digest. The frozen install, lint, types, format, build and static composition passed. The full pnpm audit returned zero advisories. The public version endpoint served 0.59.25 at 56d1f0fccbfe2a14ba85f093f678252a732406fc when checked. The endpoint does not report the Node runtime. UAT NOT RUN.
