---
repository: tuyoisaza/PitchBoost
repository_url: https://github.com/tuyoisaza/PitchBoost
default_branch: main
observed_repository_sha: 91740406d829b024a02c933c75896cf3121104ff
observed_at_utc: "2026-12-24T23:10:53Z"
phdk_version: "5.1.2"
phdk_canonical_version: "5.1.2"
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.15.0 <27"
      resolved: "26.15.0 source pin"
      deployed: UNVERIFIED
  frameworks:
    - name: Express
      resolved: "4.22.3"
    - name: Vite
      resolved: "6.4.6"
    - name: oidc-provider
      resolved: "9.16.3"
  package_managers:
    - name: npm
      resolved: "lockfile v3"
  data_engines:
    - name: PostgreSQL
      deployed: UNVERIFIED
    - name: Firestore
      deployed: UNVERIFIED
  images:
    - name: application
      declared: "node:26.15.0-bookworm-slim"
      deployed: UNVERIFIED
stack_review:
  status: PARTIAL
  reviewed_at_utc: "2026-12-24T23:10:53Z"
  evidence: "PitchBoost SECURITY_REPORT.md. npm audit reported zero findings. Live runtime, OS, data engines and negotiated cryptography remain unverified."
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

PitchBoost 0.3.87 merged in [PR #112](https://github.com/tuyoisaza/PitchBoost/pull/112). Source review only. No product acceptance claim.
