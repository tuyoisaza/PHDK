---
repository: tuyoisaza/XeniaCharis
repository_url: https://github.com/tuyoisaza/XeniaCharis
default_branch: main
observed_repository_sha: aeb53b16b21f39e5456a40b53293a9f7b39803a9
observed_at_utc: "2026-12-10T05:15:54.380050+00:00"
phdk_version: "4.4.1"
phdk_canonical_version: "4.4.1"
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
  reviewed_at_utc: "2026-12-10T05:15:54.380050+00:00"
  evidence: https://github.com/tuyoisaza/XeniaCharis/blob/aeb53b16b21f39e5456a40b53293a9f7b39803a9/docs/phdk/lifecycle/20261209-upgrade-441-maintenance/VALIDATION.md
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

PHDK 4.4.1 manifest and managed instructions were verified after PR #443. Compatible tooling maintenance PR #444 delivered product v0.21.5. typescript-eslint 8.75.0 natively resolves minimatch 11.0.12; both prior advisories are removed. Frozen lockfile install with scripts disabled, full web ESLint, source/release/document checks passed. OSV queried 749 resolved npm/PyPI versions with no findings.

Coverage remains PARTIAL: effective runtimes, OS/image digests, database engine versions and PQC negotiation are UNVERIFIED. Zero queried advisories is not universal security clearance. Runtime/framework pins and application behavior are unchanged.

Provider readback before the maintenance merge showed successful existing deployments; v0.21.5 deployment was not yet confirmed when this snapshot was prepared. UAT NOT RUN. No provider writes, key changes, database queries or product tests.
