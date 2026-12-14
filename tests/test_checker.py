from ip_scout.checker import score

VULTR = {"query": "108.61.219.200", "country": "United States", "city": "Los Angeles",
         "isp": "Choopa", "org": "Vultr Holdings, LLC", "as": "AS20473 The Constant Company, LLC",
         "proxy": False, "hosting": True, "reverse": "108.61.219.200.vultrusercontent.com"}
CLEAN = {"query": "203.0.113.10", "country": "United States", "city": "Austin",
         "isp": "Example Broadband", "org": "Example Broadband", "as": "AS64500 Example",
         "proxy": False, "hosting": False, "reverse": "pool.example.net"}


def test_datacenter_ip_scores_low():
    r = score(VULTR)
    assert r.is_hosting and r.score <= 50


def test_clean_ip_scores_high():
    assert score(CLEAN).score >= 85
