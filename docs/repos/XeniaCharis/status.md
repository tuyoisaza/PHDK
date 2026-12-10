---
repository: tuyoisaza/XeniaCharis
repository_url: https://github.com/tuyoisaza/XeniaCharis
default_branch: main
observed_repository_sha: e4590942dbd3606d98060aac8ec914add8dd3687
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
  status: FINDINGS
  reviewed_at_utc: "2026-12-10T05:15:54.380050+00:00"
  evidence: https://github.com/tuyoisaza/XeniaCharis/blob/e4590942dbd3606d98060aac8ec914add8dd3687/docs/phdk/2026-12-09-upgrade-441.md
  findings:
    critical: 0
    high: 0
    medium: 2
    low: 0
central_status_source: PHDK
---

PHDK 4.4.1 manifest (157 files) and native managed instructions verified on main after PR #443. Product version remains 0.21.4; this is a standards-only change.

Bounded OSV review queried 747 resolved npm/PyPI package versions. minimatch 10.2.6 has GHSA-c859-jr93-m5j4 and GHSA-g3hv-75wg-m249; fixed floors are 11.0.8 and 11.0.1. A parent-tool upgrade or major-compatible migration requires assessment. Coverage remains PARTIAL: image digests, OS packages, effective runtimes, data-engine versions and PQC negotiation are UNVERIFIED. No clean-security or risk-acceptance claim.

Railway metadata showed three successful service deployments at preceding product SHA 195c00649ed9cf11426c8591e333a4e49c01547a; the standards-only receipt SHA above was not deployment-verified. UAT NOT RUN. No provider writes, keys or database changes.
