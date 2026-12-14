---
repository: tuyoisaza/InmotionTitan
repository_url: https://github.com/tuyoisaza/InmotionTitan
default_branch: main
observed_repository_sha: a6cc0b0c0cf1e33de89c6ed7789bfd7f08fecace
observed_at_utc: 2026-12-14T18:44:57Z
phdk_version: 5.1.2
phdk_canonical_version: 5.1.2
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
  reviewed_at_utc: 2026-12-14T18:44:57Z
  evidence: "https://github.com/tuyoisaza/InmotionTitan/blob/a6cc0b0c0cf1e33de89c6ed7789bfd7f08fecace/docs/phdk/lifecycle/2026-12-13-maintenance/STACK_REVIEW.json"
  findings:
    critical: 0
    high: 6
    medium: 2
    low: 1
central_status_source: PHDK
---

InmotionTitan 0.105.73 merged via [PR #260](https://github.com/tuyoisaza/InmotionTitan/pull/260). PHDK 5.1.2 verified against d504341576f0747a8aff8b02be85e264703a158a. Node 26.15.0 and pnpm 11.29.1 verified locally. No advisories returned by pnpm audit for 321 dependencies. Application dependency and image declarations unchanged since #249.

Coverage PARTIAL. GAPS_FOUND retains historical immutable Legacy counts above without reassessing exploitability. Deployed runtimes, OS patches, PostgreSQL server and effective TLS negotiation remain unverified. UAT not run.
