---
repository: tuyoisaza/XeniaCharis
repository_url: https://github.com/tuyoisaza/XeniaCharis
default_branch: main
observed_repository_sha: ca6d831131d8d354b876226de4e89fccd2bdc978
observed_at_utc: "2026-12-10T05:49:29.377674+00:00"
phdk_version: "5.0.0"
phdk_canonical_version: "5.0.0"
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: "24.24.0"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
    - name: python
      declared: "3.12.16 source build"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  frameworks:
    - name: next
      resolved: "16.4.5"
    - name: fastapi
      resolved: "0.143.3"
  package_managers:
    - name: pnpm
      declared: "11.25.0"
    - name: uv
      declared: "0.13.5"
  data_engines:
    - name: PostgreSQL
      deployed: UNVERIFIED
    - name: Redis
      deployed: UNVERIFIED
  images:
    - name: python
      declared: "python:3.12-slim-trixie"
stack_review:
  status: PARTIAL
  reviewed_at_utc: "2026-12-10T05:49:29.377739+00:00"
  evidence: https://github.com/tuyoisaza/XeniaCharis/blob/ca6d831131d8d354b876226de4e89fccd2bdc978/docs/phdk/lifecycle/20261209-upgrade-500/REVIEW.md
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

PHDK 5.0.0 published through XeniaCharis PR #446, application metadata v0.21.7. All 158 manifest files and the managed block are subject to remote verification. Fresh 749-package OSV lookup found no advisories; no dependency or application behavior changes.

STACK_REVIEW_COVERAGE: PARTIAL. STACK_SECURITY_STATUS: UNVERIFIED. Runtime binaries, image digests, database engines and eight cryptographic boundaries remain unverified. Node 26 compatibility assessment remains incomplete; no major migration or provider change was authorized. Prior minimatch findings were already repaired by PR #444.

Railway metadata before this standards delivery referenced v0.21.6: one service SUCCESS, two SLEEPING. This is not runtime health or v0.21.7 deployment proof. UAT NOT RUN. Auto Force not activated.
