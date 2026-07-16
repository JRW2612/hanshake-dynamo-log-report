import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth for the fixed access.log shipped with this task.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_nonempty():
    _load_report()


def test_total_requests():
    data = _load_report()
    assert data.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    data = _load_report()
    assert data.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    data = _load_report()
    assert data.get("top_path") == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
    )
