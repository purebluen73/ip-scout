# AGENTS.md

Project: IP Scout — one-command quality check for a VPS / exit-node IP.

## Rules for coding agents working in this repo
- Python 3.10+, standard library only at runtime. No new dependencies without updating this file.
- Every scoring rule change needs a test in tests/test_checker.py with a realistic fixture.
- Never print or commit API keys; the lookup API used is keyless by design.
- Keep CLI output stable: `score N/100` line first, notes after. `--json` is a public interface.
- Run `python -m pytest -q` before declaring a task done.
