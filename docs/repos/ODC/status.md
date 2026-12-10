---
repository: tuyoisaza/ODC
repository_url: https://github.com/tuyoisaza/ODC
default_branch: main
observed_repository_sha: 6ed1a43f7146d759eef600e4a63515adc92452ce
observed_at_utc: 2026-12-10T07:20:33.977066+00:00
phdk_version: 5.1.0
phdk_canonical_version: 5.1.0
phdk_status: CURRENT
tech_stack:
  runtimes:
    - name: Python (static asset scripts)
      declared: "3.14.11 (.python-version)"
      resolved: "3.14.7 inspected workstation; no install performed"
      deployed: UNVERIFIED
  frameworks: []
  package_managers:
    - name: pip requirements
      declared: "Pillow==13.0.0 (requirements.txt)"
      resolved: "NOT_INSTALLED in inspected host"
  data_engines: []
  images:
    - name: Pillow
      declared: 13.0.0
      resolved: "NOT_INSTALLED in inspected host"
stack_review:
  status: PARTIAL
  reviewed_at_utc: 2026-12-10T07:20:33.977066+00:00
  evidence: "ODC docs/phdk/lifecycle/20261210-odc-secure-downloads/SECURITY_REVIEW.md; six categories assessed; HTTP source gap repaired; external effective stack remains partially unverified"
  findings:
    critical: 0
    high: 0
    medium: 0
    low: 0
central_status_source: PHDK
---

## Notes

- Source maintenance 0.1.13 published through https://github.com/tuyoisaza/ODC/pull/78, main 6ed1a43f7146d759eef600e4a63515adc92452ce. PHDK 5.1.0 manifest remains pinned to 2243fcb7ed07114ac455d3dec5c21ad2d12183a0.
- STANDARDS_SYNC: CURRENT. STACK_REVIEW_COVERAGE: PARTIAL for effective installed/deployed stack; six source categories evaluated. STACK_SECURITY_STATUS: UNVERIFIED externally, source HTTP gap repaired. Counts above concern confirmed source findings, not a clean security certification.
- Python declaration patched to 3.14.11; host observed 3.14.7 with OpenSSL 3.5.7, no workstation installation authorized. Pillow 13.0.0 remains declared, not installed in inspected host. Exact OSV tuple query returned no advisories on 2026-12-10; native/transitive runtime unknown.
- Collector now requires HTTPS, rejects URL credentials and unsafe inputs, restricts initial and redirected curl protocols, disables implicit curl configuration and limits redirects/time. Five mocked offline contract tests passed. No real downloads or browser journeys run.
- curl 8.23.0 Windows Schannel observed; external TLS key exchange/signature and PQC compatibility remain UNVERIFIED, with no risk acceptance or provider changes implied. No deployed service evidence. UAT NOT RUN. Separate web redesign untouched.
- Sources: https://www.python.org/downloads/release/python-31411/ ; https://pillow.readthedocs.io/en/stable/installation/python-support.html ; https://curl.se/docs/sslcerts.html ; https://api.osv.dev/v1/querybatch .
