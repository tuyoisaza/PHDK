---
repository: tuyoisaza/PitchBoost
repository_url: https://github.com/tuyoisaza/PitchBoost
default_branch: main
observed_repository_sha: d2662dd3c93b6d00fece5b133c10a23e24e56873
observed_at_utc: "2026-12-10T17:58:40Z"
phdk_version: "5.1.0"
phdk_canonical_version: "5.1.0"
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=22.23.5 <23 || >=24.22.3 <25"
      resolved: "22.23.5 source pin"
      deployed: UNVERIFIED
  frameworks:
    - name: React
      resolved: "19.2.7"
    - name: Vite
      resolved: "6.4.5"
    - name: Express
      resolved: "4.22.3"
  package_managers:
    - name: npm
      resolved: "lockfile v3; build npm UNVERIFIED"
  data_engines:
    - name: PostgreSQL
      deployed: UNVERIFIED
    - name: Firestore
      deployed: UNVERIFIED
  images:
    - name: application
      declared: "node:22.23.5-bookworm-slim"
      deployed: UNVERIFIED
stack_review:
  status: PARTIAL
  reviewed_at_utc: "2026-12-10"
  evidence: "GAPS_FOUND. Node pins lag December security releases. npm audit reported four affected entries, including propagated entries. Deployed runtime, image contents, datastore versions and effective cryptography remain unverified."
  findings:
    critical: 2
    high: 1
    medium: 0
    low: 1
central_status_source: PHDK
---

PitchBoost 0.3.48 is merged via [PR #73](https://github.com/tuyoisaza/PitchBoost/pull/73). Production revision is unverified.
