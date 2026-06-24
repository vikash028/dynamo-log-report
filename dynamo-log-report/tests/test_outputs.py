import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "report.json not found at /app/report.json"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Verifies instruction.md criterion: the report states how many requests there were.
    The access.log contains exactly 6 log lines, so total_requests must equal 6.
    """
    report = _load_report()
    assert "total_requests" in report, "report.json missing key 'total_requests'"
    assert report["total_requests"] == 6, (
        f"expected total_requests=6, got {report['total_requests']}"
    )


def test_unique_ips():
    """Verifies instruction.md criterion: the report identifies the clients involved.
    The access.log contains 3 distinct IP addresses, so unique_ips must equal 3.
    """
    report = _load_report()
    assert "unique_ips" in report, "report.json missing key 'unique_ips'"
    assert report["unique_ips"] == 3, (
        f"expected unique_ips=3, got {report['unique_ips']}"
    )


def test_top_path():
    """Verifies instruction.md criterion: the report identifies which pages were popular.
    /index.html appears 3 times (most frequent), so top_path must equal '/index.html'.
    """
    report = _load_report()
    assert "top_path" in report, "report.json missing key 'top_path'"
    assert report["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {report['top_path']}"
    )
