---
repository: tuyoisaza/DomiForecAIst
repository_url: https://github.com/tuyoisaza/DomiForecAIst
default_branch: main
observed_repository_sha: f5435b12efee10e7ce9ee7cb82760676825987fe
observed_at_utc: 2026-12-09T19:17:18Z
phdk_version: 4.4.1
phdk_canonical_version: 4.4.1
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.15.0 <27 (apps/web/package.json); apps/web/.node-version 26.15.0"
      resolved: "26.15.0 (isolated validation binary; official SHA-256 recorded in lifecycle evidence)"
      deployed: "UNVERIFIED; Railpack selection and production service overrides were not inspected"
    - name: python
      declared: "3.13.18 (apps/api/.python-version); project requires >=3.12; builder source tag python:3.14.10-slim-bookworm"
      resolved: "UNVERIFIED (image not built in this task)"
      deployed: "UNVERIFIED (effective runtime and image digest not observed)"
  frameworks:
    - name: next
      resolved: "16.5.1 (package manifest and lock)"
    - name: react
      resolved: "19.2.9"
    - name: next-auth
      resolved: "5.0.0-beta.31"
    - name: fastapi
      resolved: "0.140.0 (apps/api/requirements.txt)"
    - name: sqlalchemy
      resolved: "2.0.51 (apps/api/requirements.txt)"
    - name: pydantic
      resolved: "2.13.4 (apps/api/requirements.txt)"
  package_managers: []
  data_engines:
    - name: postgresql
      deployed: "UNVERIFIED"
  images:
    - "apps/api/Dockerfile: python:3.14.10-slim-bookworm source tag; built/deployed digest UNVERIFIED"
stack_review:
  status: PARTIAL
  reviewed_at_utc: null
  evidence: "Domi main f5435b12efee10e7ce9ee7cb82760676825987fe; latest scoped delta: docs/phdk/lifecycle/2026-12-08-local-node26/68-secure/SECURITY_REPORT.md"
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

DomiForecAIst main is verified after PR [#208](https://github.com/tuyoisaza/DomiForecAIst/pull/208), merge SHA `f5435b12efee10e7ce9ee7cb82760676825987fe`, application version 0.10.45. One bounded public `GET /health/version` returned HTTP 200 JSON with `Cache-Control: no-store, max-age=0`, version 0.10.45, PHDK 4.4.1 and the same commit SHA (built 2026-12-09 19:00:47 UTC). This confirms the responding web artifact at request time, not all replicas. The API service was last verified at 0.10.13 / SHA `4177ac5090d6e189afc33e5debc63cffc2f67f4e` after PR #207; no API readback was made after #208, so its current serving revision is UNVERIFIED.

The API-key source remediation is merged: stored values are hashed, each newly created value is revealed once, and list/data surfaces redact tokens. The existing Alembic data migration was not executed and database rows were not inspected; migration effect and data state remain UNVERIFIED. No direct database access or credential/provider changes occurred.

Node 26.15.0 is declared and locally resolved; the effective deployed Node version remains UNVERIFIED. Python runtime/image digest, PostgreSQL, TLS, provider storage/backup controls and recovery remain UNVERIFIED. Stack review coverage is PARTIAL and `STACK_SECURITY_STATUS=GAPS_FOUND`; Test-as-role and admin create/delete audit controls remain GAPs without runtime evidence. UAT is DEFERRED — OWNER OPT-IN; UAT NOT RUN.
