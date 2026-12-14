import json
from unittest.mock import patch

import pytest

from ip_scout.checker import check, score

VULTR = {"query": "108.61.219.200", "country": "United States", "city": "Los Angeles",
         "isp": "Choopa", "org": "Vultr Holdings, LLC", "as": "AS20473 The Constant Company, LLC",
         "proxy": False, "hosting": True, "reverse": "108.61.219.200.vultrusercontent.com"}
CLEAN = {"query": "24.48.0.1", "country": "Canada", "city": "Montreal",
         "isp": "Rogers Communications Canada Inc.", "org": "Rogers Communications Canada Inc.",
         "as": "AS812 Rogers Communications Canada Inc.", "proxy": False, "hosting": False,
         "reverse": "24-48-0-1.dsl.static.rogers.com"}


def test_datacenter_ip_scores_low():
    r = score(VULTR)
    assert r.is_hosting and r.score <= 50


def test_clean_ip_scores_high():
    assert score(CLEAN).score >= 85


def test_missing_query_is_rejected():
    incomplete = CLEAN.copy()
    del incomplete["query"]

    with pytest.raises(ValueError, match="query"):
        score(incomplete)


@pytest.mark.parametrize("query", [None, "", "not-an-ip"])
def test_invalid_query_is_rejected(query):
    with pytest.raises(ValueError, match="query"):
        score({**CLEAN, "query": query})


@pytest.mark.parametrize("field", ["proxy", "hosting"])
def test_missing_scoring_flag_is_rejected(field):
    incomplete = CLEAN.copy()
    del incomplete[field]

    with pytest.raises(ValueError, match=field):
        score(incomplete)


@pytest.mark.parametrize("field", ["proxy", "hosting"])
def test_null_scoring_flag_is_rejected(field):
    incomplete = {**CLEAN, field: None}

    with pytest.raises(ValueError, match=field):
        score(incomplete)


def test_null_reverse_dns_is_treated_as_missing():
    report = score({**CLEAN, "reverse": None})

    assert "No reverse DNS set." in report.notes


@pytest.mark.parametrize(
    ("ip", "message"),
    [("192.168.1.10", "private range"), ("203.0.113.10", "reserved range")],
)
def test_private_and_reserved_lookup_failures_do_not_produce_a_score(ip, message):
    failure = {"status": "fail", "message": message}
    with patch("ip_scout.checker.urllib.request.urlopen") as urlopen:
        urlopen.return_value.__enter__.return_value.read.return_value = json.dumps(failure).encode()

        with pytest.raises(RuntimeError, match=message):
            check(ip)


def test_api_timeout_propagates_without_a_score():
    with patch("ip_scout.checker.urllib.request.urlopen", side_effect=TimeoutError("timed out")) as urlopen:
        with pytest.raises(TimeoutError, match="timed out"):
            check(CLEAN["query"])

    assert urlopen.call_args.kwargs["timeout"] == 8.0
