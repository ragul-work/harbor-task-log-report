import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_total_requests():
    """Verify how many requests there were.

    This corresponds to the instruction.md success criterion:
    "how many requests there were"
    """
    assert REPORT_PATH.exists(), "report.json not found"
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == 6, f"Expected 6 requests, got {data.get('total_requests')}"


def test_clients_involved():
    """Verify the clients involved.

    This corresponds to the instruction.md success criterion:
    "the clients involved"
    """
    assert REPORT_PATH.exists(), "report.json not found"
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"


def test_popular_pages():
    """Verify which pages were popular.

    This corresponds to the instruction.md success criterion:
    "which pages were popular"
    """
    assert REPORT_PATH.exists(), "report.json not found"
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == "/index.html", f"Expected top path to be '/index.html', got {data.get('top_path')}"

