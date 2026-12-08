---
repository: tuyoisaza/DomiForecAIst
repository_url: https://github.com/tuyoisaza/DomiForecAIst
default_branch: main
observed_repository_sha: 87ce5313c59add5fa1101cf5558bc79e7a144ea6
observed_at_utc: 2026-12-08T19:42:13Z
phdk_version: 4.4.1
phdk_canonical_version: 4.4.1
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=26.14.0 <27 (apps/web/package.json); apps/web/.node-version 26.14.0"
      resolved: "26.14.0 (isolated validation binary)"
      deployed: "UNVERIFIED; /health/version confirms the web artifact but does not expose Node; API read timed out"
    - name: python
      declared: "3.13.18 (apps/api/.python-version); API builder source pin python:3.14.10-slim-bookworm"
      resolved: "UNVERIFIED (image not built in this run)"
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
  package_managers:
    - name: npm
      resolved: "11.19.0; npm ci used with lifecycle scripts disabled"
  data_engines:
    - name: postgresql
      deployed: "UNVERIFIED"
  images:
    - "apps/api/Dockerfile: python:3.14.10-slim-bookworm source tag; built/deployed digest UNVERIFIED"
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-08T19:42:13Z
  evidence: "Domi main 87ce5313c59add5fa1101cf5558bc79e7a144ea6; docs/phdk/lifecycle/2026-12-08-local-node26/68-secure/SECURITY_REPORT.md; PHDK_CHECK_REPORT.md"
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 1
central_status_source: PHDK
---

DomiForecAIst main was independently verified after PR [#206](https://github.com/tuyoisaza/DomiForecAIst/pull/206), merge SHA `87ce5313c59add5fa1101cf5558bc79e7a144ea6`, web 0.10.43 and API 0.10.12. PHDK 4.4.1 is current against canonical main SHA `5e93403e9425a7c98f431317d56c0145ae985efb`; the official updater and remote vendor gate confirmed 157/157 exact manifest entries and the managed native block.

The bounded web `GET /health/version` returned HTTP 200 with `no-store`, version 0.10.43, PHDK 4.4.1 and the exact current main SHA. The single bounded API request timed out after 8 seconds, so its served revision is UNVERIFIED. The effective deployed Node/Python versions, image digest, TLS and database/backup controls remain UNVERIFIED. Local Node 26.14.0 was verified in isolation; npm audit reported zero advisories and OSV returned no affected result for 64 pinned Python distributions.

Stack review remains PARTIAL. CHK-20261208-007 remains a Low documentation/source-mapping gap in the 210-row CRUD matrix; runtime evidence is unavailable. UAT Prep/UAT/UAT Fix are DEFERRED — OWNER OPT-IN; UAT NOT RUN.
