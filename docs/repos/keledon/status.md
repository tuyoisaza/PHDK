---
repository: tuyoisaza/keledon
repository_url: https://github.com/tuyoisaza/keledon
default_branch: main
observed_repository_sha: ea295e4a80c60c4e2986abab9f39503daf29acaa
observed_at_utc: 2026-12-10T06:30:14.436285+00:00
phdk_version: 5.0.0
phdk_canonical_version: 5.0.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=24.24.0 <25; main Docker pins 24.24.0"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  frameworks:
    - "Locks: API Nest11.1.24, Cloud Nest11.2.12, Prisma5.22.0, Electron44.12.2"
    - "RBAC Nest11.2.12/Jest30.5.2; AutoBrowse Fastify5.12.8 with locks"
  package_managers:
    - "npm lock format3; metadata host npm10.9.8, build/deployed UNVERIFIED"
  data_engines:
    - "Provider image declarations: PostgreSQL18, floating Qdrant, Speaches0.9.0-rc.3-cpu; actual server revisions UNVERIFIED"
  images:
    - "Node24.24.0 slim/alpine; floating nginx:alpine/Python3.11-slim; digests UNVERIFIED"
stack_review:
  status: FINDINGS
  reviewed_at_utc: 2026-12-10T06:30:14.436285+00:00
  evidence: https://github.com/tuyoisaza/keledon/blob/ea295e4a80c60c4e2986abab9f39503daf29acaa/docs/phdk/lifecycle/20261209-security-maintenance/MS-SEC-03_REVIEW.md
  findings:
    critical: 0
    high: 0
    medium: 5
    low: 0
central_status_source: PHDK
---

Product5.9.5 published through PR305; closure PR306. Explicitly approved packaging/RBAC/AutoBrowse migrations delivered: tar8.1.7, node-gyp13.2.0, asar4.3.4/universal3.0.6, Nest11, maintained CLI editor, Jest30 and Fastify5. Existing Node24.24.0, GCM and artifact-version source maintenance retained. No installer binary published.

Counts are unique returned advisory candidates from all12 tracked nonhistorical locks on2026-12-10, not proven reachable vulnerabilities or security certification. Browser retains a moderate glob7 branch through Squirrel temporary cleanup; unchanged API/Cloud/Agent moderate findings remain. Four migrated graphs returned no advisories. Static/API review and source delivery PASS; actual native/package/production compatibility UNVERIFIED. Whole-product coverage PARTIAL and security GAPS_FOUND.

One cryptographic inventory retains28 boundaries,23 UNVERIFIED and5 asymmetric-PQC N/A. No PQC deployment claim or risk exception. The named major migration is now owner-authorized and completed in source; unrelated Node-major/provider/key/data changes remain separately scoped. Web/API bounded version reads returned403; deployment UNVERIFIED. No local application tests/build/lint or UAT. UAT NOT RUN.
