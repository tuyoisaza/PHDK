---
repository: tuyoisaza/DomiForecAIst
repository_url: https://github.com/tuyoisaza/DomiForecAIst
default_branch: main
observed_repository_sha: 8c656b7179d046113ddeeea38d4b4f28b7fef9f9
observed_at_utc: 2026-12-09T23:08:15Z
phdk_version: 4.4.1
phdk_canonical_version: 4.4.1
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.15.0 <27 (apps/web/package.json); apps/web/.node-version 26.15.0"
      resolved: "26.15.0 (isolated validation binary)"
      deployed: "UNVERIFIED; Railpack selection and service overrides were not inspected"
    - name: python
      declared: "3.13.18 (apps/api/.python-version); project requires >=3.12; builder source tag python:3.14.10-slim-bookworm"
      resolved: "UNVERIFIED (image not built)"
      deployed: "UNVERIFIED (effective runtime and image digest not observed)"
  frameworks:
    - name: next
      resolved: "16.5.1"
    - name: react
      resolved: "19.2.9"
    - name: next-auth
      resolved: "5.0.0-beta.31"
    - name: fastapi
      resolved: "0.140.0"
    - name: sqlalchemy
      resolved: "2.0.51"
    - name: pydantic
      resolved: "2.13.4"
  package_managers: []
  data_engines:
    - name: postgresql
      deployed: "UNVERIFIED"
  images:
    - "apps/api/Dockerfile: python:3.14.10-slim-bookworm source tag; built/deployed digest UNVERIFIED"
stack_review:
  status: PARTIAL
  reviewed_at_utc: null
  evidence: "Domi main 8c656b7179d046113ddeeea38d4b4f28b7fef9f9; docs/phdk/lifecycle/2026-12-08-local-node26/68-secure/SECURITY_REPORT.md"
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

Domi main was verified after PR [#209](https://github.com/tuyoisaza/DomiForecAIst/pull/209), merge SHA `8c656b7179d046113ddeeea38d4b4f28b7fef9f9`; web 0.10.47 and API 0.10.14. PHDK sync is VERIFIED at 4.4.1 (157/157 canonical manifest mappings).

One bounded GET to `https://domi.odcway.com/health/version` at 2026-12-09T23:06:17Z returned HTTP 200 JSON with `Cache-Control: no-store`, version 0.10.47, PHDK 4.4.1, full commit SHA `8c656b7179d046113ddeeea38d4b4f28b7fef9f9`, and build time `2026-12-09T22:35:33.541Z`. This confirms the responding web artifact only, not all replicas or behavior. One bounded GET to `https://domiapi.odcway.com/health/version` timed out after 12 seconds with zero response bytes; no retry was made and the API serving revision remains UNVERIFIED.

`STACK_REVIEW_COVERAGE=PARTIAL` and `STACK_SECURITY_STATUS=GAPS_FOUND`. Source changes add transactional admin audit and guarded synthetic Test-as-role. Runtime behavior remains UNVERIFIED. The API-key remediation source and migration are published; because the API version endpoint did not respond, startup/migration execution and stored data state remain UNVERIFIED. Node 26.15.0 was resolved in isolated local validation; deployed Node, Python image/runtime, provider storage, TLS/PQC, and backup controls remain UNVERIFIED. UAT is DEFERRED — OWNER OPT-IN; UAT NOT RUN.
