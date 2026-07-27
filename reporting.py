import json
from datetime import datetime, timezone
from pathlib import Path


def generate_json_report(findings):
    total_checks = len(findings)

    passed = sum(
        1 for finding in findings
        if finding["status"] == "PASS"
    )

    failed = sum(
        1 for finding in findings
        if finding["status"] == "FAIL"
    )

    high = sum(
        1 for finding in findings
        if finding["severity"] == "HIGH"
    )

    medium = sum(
        1 for finding in findings
        if finding["severity"] == "MEDIUM"
    )

    low = sum(
        1 for finding in findings
        if finding["severity"] == "LOW"
    )

    report = {
        "scan_time": datetime.now(timezone.utc).isoformat(),

        "summary": {
            "total_checks": total_checks,
            "passed": passed,
            "failed": failed,
            "high": high,
            "medium": medium,
            "low": low
        },

        "findings": findings
    }

    report_path = Path("reports/security_audit.json")

    with open(report_path, "w") as file:
        json.dump(report, file, indent=4)

    return report_path