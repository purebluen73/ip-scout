# Codex Evidence Pack (template — fill in after your Codex session)

Project: IP Scout. Problem: VPS IP reputation is invisible before purchase.

| Lifecycle stage | What was done | Model / reasoning effort | Evidence (commit / screenshot) |
|---|---|---|---|
| Understand | Done by the author before this session; the project description was already present. | N/A — before this session | Existing repository state at clone. |
| Plan | Done by the author before this session; CLI shape and stdlib-only runtime constraint were already documented. | N/A — before this session | Existing `AGENTS.md` and project files. |
| Build | Done by the author before this session; checker and CLI existed at clone. | N/A — before this session | Existing repository state at clone. |
| Test | Ran `python -m pytest -q`: 14 passed in 0.02s; total command time 0.19s with 99.9% of the 300s timeout remaining. No failures needed fixing. | GPT-6 (Codex); exact reasoning effort is not exposed by the runtime. | Test coverage commits `54a84286eba850aea43b1d29747ac21cd217ef2d` and `e2c7db82417a8a11516bfb666e1b1b4b74886aa7`; original verification commit `2a00f89ecfa54c43ee17a5f40d5aa3d81a91db60`. |
| Review | Rejected missing or invalid query IPs and missing or non-boolean `proxy`/`hosting` flags; treated null reverse DNS as absent. Confirmed private/reserved API failures and timeouts stop without a score. | GPT-6 (Codex); exact reasoning effort is not exposed by the runtime. | `54a84286eba850aea43b1d29747ac21cd217ef2d`, `e2c7db82417a8a11516bfb666e1b1b4b74886aa7`; [ip-api JSON contract](https://ip-api.com/docs/api:json). |
| Document | Added a live CLI output example to README and filled this pack with the session's review, test, and automation evidence. | GPT-6 (Codex); exact model variant and reasoning effort are not exposed by the runtime. | README output captured from `108.61.219.200` on 2026-12-14; this evidence pack. |
| Ship | Done by the author before this session; the repository was already public when cloned. | N/A — before this session | Existing origin branch at clone: `70a82bf`. |
| Automate | Added a push-triggered GitHub Actions workflow that installs pytest and runs `python -m pytest -q`; verified the push-triggered GitHub-hosted run succeeded. | GPT-6 (Codex); exact reasoning effort is not exposed by the runtime. | Workflow commit `7eecae9f414d0adbb306da900a92498f259a07de`; [GitHub Actions run 49305263038](https://github.com/purebluen73/ip-scout/actions/runs/49305263038). |
