import argparse
import json
import sys
from dataclasses import asdict

from .checker import check


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="ip-scout", description="Check how clean a VPS/exit IP looks before you pay for it.")
    p.add_argument("ips", nargs="+", help="IP address(es) to check")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    args = p.parse_args(argv)
    reports = []
    for ip in args.ips:
        try:
            reports.append(check(ip))
        except Exception as exc:  # noqa: BLE001 - CLI should report, not crash
            print(f"{ip}: error: {exc}", file=sys.stderr)
    if args.json:
        print(json.dumps([asdict(r) for r in reports], indent=2, ensure_ascii=False))
    else:
        for r in reports:
            print(f"\n{r.ip}  score {r.score}/100")
            print(f"  location : {r.city}, {r.country}")
            print(f"  network  : {r.asn} ({r.org or r.isp})")
            print(f"  flags    : hosting={r.is_hosting} proxy={r.is_proxy}")
            for n in r.notes:
                print(f"  - {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
