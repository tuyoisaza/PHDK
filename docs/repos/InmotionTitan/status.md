---
repository: tuyoisaza/InmotionTitan
repository_url: https://github.com/tuyoisaza/InmotionTitan
default_branch: main
observed_repository_sha: 24d660e016dd47d491246e211fdb5f49c45725c9
observed_at_utc: 2026-12-13T14:31:58Z
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.15.0 <27"
      resolved: "verification Node 26.15.0; ambient host versions not deployment evidence"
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
      declared: "11.29.1"
      resolved: "11.29.1"
      deployed: UNVERIFIED
  data_engines:
    - name: postgresql
      declared: "PostgreSQL; current server patch unverified"
      resolved: UNVERIFIED
      deployed: UNVERIFIED
  images:
    - name: postgres
      declared: "18.7-bookworm"
      resolved: "sha256:e742a2668255221388004f3a42b6150a2103f5054ab3a4a93ae9e4f01e551c35"
      deployed: UNVERIFIED
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-13T14:31:58Z
  evidence: "https://github.com/tuyoisaza/InmotionTitan/blob/24d660e016dd47d491246e211fdb5f49c45725c9/docs/phdk/lifecycle/2026-12-13-maintenance/STACK_REVIEW.json"
  findings:
    critical: 0
    high: 6
    medium: 2
    low: 1
central_status_source: PHDK
---

InmotionTitan 0.105.62 merged via PR #249. Node 26.15.0 and pnpm 11.29.1 verified in local checks and pinned in both Railpack configurations. API client utilities updated independently from the managed PostgreSQL engine. Types, server and web compilation and 16 hermetic tests passed. pnpm audit reported zero advisories across 321 dependencies.

Coverage PARTIAL. GAPS_FOUND includes historical immutable legacy findings retained above without reassessing exploitability. Deployed runtimes, OS patches, PostgreSQL server and effective TLS negotiation were not established by source checks. UAT not run.
