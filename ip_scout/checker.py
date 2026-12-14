"""Fetch public metadata for an IP and score how 'clean' it looks.

Annoying problem this solves: before paying for a VPS you cannot tell from
the sales page whether the IP space is datacenter-flagged, proxy-listed or
geolocated somewhere else entirely. IP Scout answers that in one command.
"""
from __future__ import annotations

import ipaddress
import json
import urllib.request
from dataclasses import dataclass, field

API = "http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,proxy,hosting,reverse,query"


@dataclass
class Report:
    ip: str
    country: str = ""
    city: str = ""
    isp: str = ""
    org: str = ""
    asn: str = ""
    reverse: str = ""
    is_proxy: bool = False
    is_hosting: bool = False
    score: int = 100
    notes: list[str] = field(default_factory=list)


def fetch(ip: str, timeout: float = 8.0) -> dict:
    ipaddress.ip_address(ip)  # raises ValueError on garbage input
    req = urllib.request.Request(API.format(ip=ip), headers={"User-Agent": "ip-scout/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.load(resp)
    if data.get("status") != "success":
        raise RuntimeError(data.get("message", "lookup failed"))
    return data


def score(data: dict) -> Report:
    query = data.get("query")
    if not isinstance(query, str) or not query:
        raise ValueError("lookup response is missing a non-empty 'query' field")
    try:
        ipaddress.ip_address(query)
    except ValueError as exc:
        raise ValueError("lookup response has an invalid 'query' IP address") from exc

    for field_name in ("proxy", "hosting"):
        if not isinstance(data.get(field_name), bool):
            raise ValueError(f"lookup response is missing a boolean {field_name!r} field")

    r = Report(
        ip=query,
        country=data.get("country", ""),
        city=data.get("city", ""),
        isp=data.get("isp", ""),
        org=data.get("org", ""),
        asn=data.get("as", ""),
        reverse=data.get("reverse") or "",
        is_proxy=bool(data.get("proxy")),
        is_hosting=bool(data.get("hosting")),
    )
    if r.is_hosting:
        r.score -= 35
        r.notes.append("Datacenter/hosting range: strict services (AI, streaming, banking) often flag these.")
    if r.is_proxy:
        r.score -= 40
        r.notes.append("Listed as proxy/VPN in public databases.")
    if "vultr" in r.reverse.lower() or "amazonaws" in r.reverse.lower():
        r.score -= 15
        r.notes.append(f"Reverse DNS exposes the cloud provider: {r.reverse}")
    if not r.reverse:
        r.notes.append("No reverse DNS set.")
    if r.score >= 85:
        r.notes.append("Looks residential/clean on public signals.")
    return r


def check(ip: str) -> Report:
    return score(fetch(ip))
