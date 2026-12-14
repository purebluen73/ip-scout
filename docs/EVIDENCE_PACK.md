# Codex Evidence Pack (template — fill in after your Codex session)

Project: IP Scout. Problem: VPS IP reputation is invisible before purchase.

| Lifecycle stage | What was done | Model / reasoning effort | Evidence (commit / screenshot) |
|---|---|---|---|
| Understand | Done by the author before this session; the project description was already present. | N/A — before this session | Existing repository state at clone. |
| Plan | Done by the author before this session; CLI shape and stdlib-only runtime constraint were already documented. | N/A — before this session | Existing `AGENTS.md` and project files. |
| Build | Done by the author before this session; checker and CLI existed at clone. | N/A — before this session | Existing repository state at clone. |
| Test | Ran `python -m pytest -q`: 10 passed in 0.05s; total command time 1.86s with 99.4% of the 300s timeout remaining. No failures needed fixing. | GPT-6 (Codex); exact model variant and reasoning effort are not exposed by the runtime. | Test cases in `54a84286eba850aea43b1d29747ac21cd217ef2d`; verification commit `2a00f89ecfa54c43ee17a5f40d5aa3d81a91db60`. |
| Review | Rejected missing or non-boolean `proxy`/`hosting` scoring signals; treated null reverse DNS as absent. Reviewed private/reserved API failures and timeout propagation; both already fail without producing a score. | GPT-6 (Codex); exact model variant and reasoning effort are not exposed by the runtime. | `54a84286eba850aea43b1d29747ac21cd217ef2d` |
| Document | Added a live CLI output example to README and filled this pack with the session's review, test, and automation evidence. | GPT-6 (Codex); exact model variant and reasoning effort are not exposed by the runtime. | README output captured from `108.61.219.200` on 2026-12-14; this evidence pack. |
| Ship | Done by the author before this session; the repository was already public when cloned. | N/A — before this session | Existing origin branch at clone: `70a82bf`. |
| Automate | Added a push-triggered GitHub Actions workflow that installs pytest and runs `python -m pytest -q`; a GitHub-hosted run was not observed during this step. | GPT-6 (Codex); exact model variant and reasoning effort are not exposed by the runtime. | `7eecae9f414d0adbb306da900a92498f259a07de` |
