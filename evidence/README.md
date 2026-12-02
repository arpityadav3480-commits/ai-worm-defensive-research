# Detection Validation Evidence (Session 3)

This folder proves the detection content in `topics/*/detection/` is **valid and usable**, not just written. All checks are reproducible and run **no malware**.

## How to reproduce

```bash
pip install yara-python sigma-cli pysigma-backend-splunk
python -I tools/validate_detections.py
```

Outputs are written to [output/](output/). Captured run: **02 Dec 2026** — see [output/tool-versions.txt](output/tool-versions.txt).

## What was tested and the result

| Check | What it proves | Result |
|---|---|---|
| **1. `sigma check`** (all 6 Sigma rule files) | Rules are schema-valid against the official pySigma validator — correct UUIDs, valid ATT&CK tags, valid conditions | **PASS — 0 errors, 0 condition errors, 0 issues** ([output/01_sigma_check.txt](output/01_sigma_check.txt)) |
| **2. YARA match test** (Topic-1 rule) | The rule fires on a crafted test artifact containing the indicator strings and stays silent on a benign container entrypoint | **PASS** — benign → no match; test artifact → `Conceptual_Container_Network_Worm_Traits` ([output/02_yara_test.txt](output/02_yara_test.txt)) |
| **3. `sigma convert -t splunk`** (all 6) | Rules compile to real Splunk SPL — the temporal/event-count correlations produce working `multisearch`/`stats` queries, proving they are deployable | **PASS — all compile** ([output/03_sigma_convert_splunk.txt](output/03_sigma_convert_splunk.txt)) |

## Fixtures (test inputs)

- [fixtures/benign_entrypoint.sh](fixtures/benign_entrypoint.sh) — a normal container startup script (negative case).
- [fixtures/suspicious_artifact.txt](fixtures/suspicious_artifact.txt) — **an inert text file, NOT malware**, containing only the indicator strings so the YARA rule has something to match (positive case). It cannot execute.

## Notes & limitations

- These are **unit-level** checks: rule validity, YARA match logic, and SIEM-query compilation. They do **not** replace testing against a live SIEM with production logs — that is the natural next step in a real deployment.
- The correlation rules express "A then B within N minutes" and "count > N" using modern Sigma **correlation** syntax (not the legacy inline `| count()` / `timeframe`), which is why they validate cleanly and convert to proper Splunk `stats` queries.
- No functional malware, exploit, or self-replicating code was created or run to produce this evidence. See [../ETHICS.md](../ETHICS.md).
