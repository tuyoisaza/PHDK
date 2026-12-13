---
repository: tuyoisaza/InmotionTitan
repository_url: https://github.com/tuyoisaza/InmotionTitan
default_branch: main
observed_repository_sha: e1c23630fd31f65263fe03ce2ffd6339aec5641e
observed_at_utc: 2026-12-13T14:21:48Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.13.1 <27"
      resolved: "verification Node 26.13.1; ambient host versions not deployment evidence"
      deployed: UNVERIFIED
  frameworks:
    - name: next
      declared: "16.4.5"
      resolved: "16.4.5"
      deployed: UNVERIFIED
    - name: react
      declared: "19.3.1"
      resolved: "19.3.1"
      deployed: UNVERIFIED
    - name: nestjs
      declared: "12.3.3"
      resolved: "12.3.3"
      deployed: UNVERIFIED
    - name: fastify
      declared: "5.12.8"
      resolved: "5.12.8"
      deployed: UNVERIFIED
  package_managers:
    - name: pnpm
      declared: "11.25.0"
      resolved: "11.25.0"
      deployed: UNVERIFIED
  data_engines:
    - name: postgresql
      declared: "PostgreSQL; current server patch unverified"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  images: []
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-13T14:21:48Z
  evidence: "https://github.com/tuyoisaza/InmotionTitan/pull/248"
  findings:
    critical: 0
    high: 6
    medium: 2
    low: 1
central_status_source: PHDK
---

InmotionTitan 0.105.61 merged via PR #248. PHDK 5.1.0 pinned at e98edc7502f2a0d35f2e7c3968d377b782653fdc. Runtime and release checks passed. pnpm audit reported zero advisories across 321 dependencies (lockfile Git blob bdadab6036b328ab5df4ba62fa20ab243821e253). Node 26.15.0 is available for maintenance.

Coverage PARTIAL. GAPS_FOUND includes historical immutable legacy findings retained above without reassessing exploitability. Runtime image, operating system, PostgreSQL patch and deployed revision remain unverified. UAT not run.
