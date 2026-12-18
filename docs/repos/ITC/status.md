---
repository: tuyoisaza/ITC
repository_url: https://github.com/tuyoisaza/ITC
default_branch: main
observed_repository_sha: 6ee9ff245d522fc9b03a1ec2b4370cd0e3023ce0
observed_at_utc: 2026-12-18T14:50:11Z
phdk_version: 5.1.2
phdk_canonical_version: 5.1.2
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: node
      declared: ">=22.24.0 <23"
      resolved: "22.24.0 (.nvmrc)"
      deployed: UNVERIFIED
  frameworks:
    - name: next
      resolved: 15.5.29
  package_managers:
    - name: npm
      declared: 10.9.2
  data_engines:
    - name: PostgreSQL
      declared: "historical image tag 18"
      deployed: UNVERIFIED
    - name: Redis
      declared: "historical image tag 8.10.1"
      deployed: UNVERIFIED
  images: []
stack_review:
  status: FINDINGS
  reviewed_at_utc: 2026-12-18T14:40:00Z
  evidence: https://github.com/tuyoisaza/ITC/blob/6ee9ff245d522fc9b03a1ec2b4370cd0e3023ce0/docs/phdk/lifecycle/20261218-consolidacion/SECURITY_REVIEW.md
  findings:
    critical: 0
    high: 0
    medium: 10
    low: 0
central_status_source: PHDK
---

ITC 0.28.448 via PR28. Five npm audits, zero critical/high. Moderate affected entries overlap: root 10, web 6, API 4, worker 4, Railway configuration 0. Compatible Node 22 and dependency updates applied. Runtime images, peer negotiation and live behavior unverified. Static checks passed. No active worker at observation. UAT NOT RUN.
