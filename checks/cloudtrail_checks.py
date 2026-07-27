import boto3


def check_cloudtrail():
    cloudtrail = boto3.client("cloudtrail")

    findings = []

    response = cloudtrail.describe_trails(
        includeShadowTrails=False
    )

    trails = response["trailList"]

    if not trails:
        findings.append({
            "resource": "AWS Account",
            "check": "CloudTrail",
            "status": "FAIL",
            "severity": "HIGH",
            "message": "No CloudTrail trail is configured"
        })

        return findings

    for trail in trails:
        trail_name = trail["Name"]

        status_response = cloudtrail.get_trail_status(
            Name=trail_name
        )

        is_logging = status_response.get("IsLogging", False)

        if is_logging:
            findings.append({
                "resource": trail_name,
                "check": "CloudTrail Logging",
                "status": "PASS",
                "severity": "NONE",
                "message": "CloudTrail trail is actively logging"
            })
        else:
            findings.append({
                "resource": trail_name,
                "check": "CloudTrail Logging",
                "status": "FAIL",
                "severity": "HIGH",
                "message": "CloudTrail trail exists but logging is disabled"
            })

    return findings