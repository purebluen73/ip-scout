# IP Scout

Before you pay for a VPS, check whether its IP space is datacenter-flagged,
proxy-listed, or geolocated somewhere else entirely. Example live lookup:

```console
$ python -m ip_scout 108.61.219.200

108.61.219.200  score 50/100
  location : Los Angeles, United States
  network  : AS20473 The Constant Company, LLC (Vultr Holdings, LLC)
  flags    : hosting=True proxy=False
  - Datacenter/hosting range: strict services (AI, streaming, banking) often flag these.
  - Reverse DNS exposes the cloud provider: 108.61.219.200.vultrusercontent.com
```

Captured from the live lookup on 2026-12-14; upstream IP metadata can change.
For machine-readable output, run `python -m ip_scout --json 108.61.219.200`.

## Why
VPS sales pages advertise locations and bandwidth, never IP reputation.
Buyers who need a clean exit IP (AI services, streaming, banking) find out
only after paying. IP Scout checks the public signals first, using test IPs
from providers' looking-glass pages.

## Develop
```bash
python -m pytest -q
```
Standard library only. See AGENTS.md for contributor/agent rules and
docs/EVIDENCE_PACK.md for the Build with Codex lifecycle evidence.
