from app.services.ioc_detect import detect_ioc_type


def test_detect_types():
    assert detect_ioc_type("1.2.3.4") == "ip"
    assert detect_ioc_type("example.com") == "domain"
    assert detect_ioc_type("user@example.com") == "email"
    assert detect_ioc_type("44d88612fea8a8f36de82e1278abb02f") == "hash"
    assert detect_ioc_type("CVE-2024-1234") == "cve"
    assert detect_ioc_type("https://x.example") == "url"
    assert detect_ioc_type("???") == "all"
