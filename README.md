# Damage Assessment & Real-World Impact Analysis Pipeline
Reorganized engineering foundation based on the requested S01–S10 architecture.

## Test
Run from the directory containing this README:
`python3 -m unittest discover -s tests -p "test_*.py"`

## CLI
`python3 security_pipeline/main.py report.json --case-id case-001 --out security_pipeline/artifacts/reports/case-001.json`

## Status
This is a foundation build, not a production-complete pipeline. The orchestrator, context, stage interfaces, impact hypotheses and fail-closed proof gate are scaffolded. PoC generation, sandbox execution adapter, observation parsing, asset analysis, calibrated risk, remediation knowledge and independent verification still require implementation and integration. It deliberately refuses host execution.
