---
repository: tuyoisaza/DomiForecAIst
repository_url: https://github.com/tuyoisaza/DomiForecAIst
default_branch: main
observed_repository_sha: 4177ac5090d6e189afc33e5debc63cffc2f67f4e
observed_at_utc: 2026-12-09T15:37:34Z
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
  evidence: "Domi main 4177ac5090d6e189afc33e5debc63cffc2f67f4e (PR #207); docs/phdk/lifecycle/2026-12-08-local-node26/68-secure/SECURITY_REPORT.md, latest scoped delta"
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

DomiForecAIst main was independently verified after PR [#207](https://github.com/tuyoisaza/DomiForecAIst/pull/207), merge SHA `4177ac5090d6e189afc33e5debc63cffc2f67f4e`, web 0.10.44 and API 0.10.13. PHDK 4.4.1 matches the freshly observed canonical PHDK main `61c976b3e0cde1b012c2da7f4617f5d127582bac`; local PHDK coherence passed 157/157.

The API-key source remediation is merged: stored values are hashed, the create flow reveals each new value once, and list/data surfaces redact tokens. The existing Alembic migration was not executed or observed in production; its effective migration state, served revision, Railpack Node selection, TLS, provider storage/backup controls and recovery remain UNVERIFIED. `INTERNAL_API_TOKEN` was not changed. Stack review coverage is PARTIAL and `STACK_SECURITY_STATUS=GAPS_FOUND`; the separate Test-as-role and admin create/delete audit controls remain GAPs without runtime evidence. UAT is DEFERRED — OWNER OPT-IN; UAT NOT RUN.
