# IP Scout

Before you pay for a VPS, check whether its IP space is datacenter-flagged,
proxy-listed, or geolocated somewhere else entirely. One command:

```bash
python -m ip_scout 108.61.219.200 104.156.230.107
python -m ip_scout --json 108.61.219.200
```

Output: location, ASN/operator, hosting & proxy flags, a 0-100 cleanliness
score, and plain-language notes explaining every deduction.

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
