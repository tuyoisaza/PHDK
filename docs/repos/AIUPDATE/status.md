---
repository: tuyoisaza/AIUPDATE
repository_url: https://github.com/tuyoisaza/AIUPDATE
default_branch: main
observed_repository_sha: 14099de5a1d3af0c9a66d8a0eeed3164e716f89c
observed_at_utc: 2026-12-10T07:10:22Z
phdk_version: "5.1.0"
phdk_canonical_version: "5.1.0"
phdk_status: CURRENT
tech_stack:
  runtimes: [{name: node, declared: ">=22 <25 (.nvmrc 22)", resolved: UNVERIFIED, deployed: UNVERIFIED}]
  frameworks: ["React 19.3.0", "Vite 7.3.7"]
  package_managers: ["npm (version unverified)"]
  data_engines: ["PostgreSQL (server version unverified), pg 8.23.1"]
  images: ["Railpack (image digest unverified)"]
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-10T07:10:22Z
  evidence: ".nvmrc, package.json, package-lock.json, railway.json, api/security.mjs, api/database.mjs"
  findings: {critical: null, high: null, medium: null, low: null}
central_status_source: PHDK
---

Node's deployed patch is unverified. Assess Node 26 compatibility with Vite, esbuild, Rollup and the Railpack image before a major migration. Retain the previous build as rollback. Password hashing uses scrypt. TLS settings for the database connection, at-rest protection, production versions and dependency advisory coverage remain unverified.
