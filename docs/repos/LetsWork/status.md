---
repository: tuyoisaza/LetsWork
repository_url: https://github.com/tuyoisaza/LetsWork
default_branch: main
observed_repository_sha: 56d1f0fccbfe2a14ba85f093f678252a732406fc
$12026-12-10T07:27:40Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - {name: Node.js, declared: ">=24.24.0", resolved: 24.20.0, deployed: UNVERIFIED}
  frameworks: [Next.js 16.4.6, NestJS 12.1.2]
  package_managers: [pnpm 11.25.0]
  data_engines: [PostgreSQL (server patch unverified)]
  images: [Node 24.24.0 bookworm-slim pinned by digest for web/API/scanner]
stack_review:
  status: PARTIAL
  $12026-12-10T07:27:40Z
  evidence: Fresh full and production pnpm audits, Node release index, service Dockerfiles, lockfile, crypto source and public version endpoint.
  findings: {critical: 0, high: 0, medium: 0, low: 0}
central_status_source: PHDK
---

LetsWork 0.59.25 was merged in [PR 265](https://github.com/tuyoisaza/LetsWork/pull/265). A bounded production version check still returned 0.59.24 and commit 12c81f26. Deployment of 0.59.25 is unverified.

Both full and production pnpm audits reported zero advisories. Frozen lock installation, lint, typechecking, formatting, production build and static API composition passed. The hooks reported Node 24.22.3, below the new production floor. All three Dockerfiles pin the verified ECR Node 24.24.0 digest. The lock resolves Next 16.4.6, fast-xml-parser 5.12.1, cross-spawn 7.1.2 and minimatch 11.0.12 for typescript-eslint. Deployed image packages, PostgreSQL patch, backup and negotiated TLS remain unverified. UAT NOT RUN.
