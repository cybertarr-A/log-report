import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json missing"

    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    assert load_report()["unique_ips"] == 3


def test_top_path():
    assert load_report()["top_path"] == "/index.html"