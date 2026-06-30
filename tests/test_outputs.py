import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_valid_json():
    """Success criterion 1: The output is valid JSON."""
    report = load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Success criterion 2: Report contains the correct total request count."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: Report contains the correct unique IP count."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: Report contains the correct most-requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"