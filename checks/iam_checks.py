import boto3
from datetime import datetime, timezone


def check_iam_mfa():
    iam = boto3.client("iam")

    findings = []

    response = iam.list_users()

    for user in response["Users"]:
        username = user["UserName"]

        mfa_response = iam.list_mfa_devices(
            UserName=username
        )

        if mfa_response["MFADevices"]:
            findings.append({
                "user": username,
                "check": "MFA",
                "status": "PASS",
                "severity": "NONE",
                "message": "MFA is enabled"
            })
        else:
            findings.append({
                "user": username,
                "check": "MFA",
                "status": "FAIL",
                "severity": "HIGH",
                "message": "MFA is not enabled"
            })

    return findings

def check_access_keys():
    iam = boto3.client("iam")

    findings = []

    response = iam.list_users()

    for user in response["Users"]:
        username = user["UserName"]

        keys_response = iam.list_access_keys(
            UserName=username
        )

        for key in keys_response["AccessKeyMetadata"]:
            access_key_id = key["AccessKeyId"]
            status = key["Status"]
            created_date = key["CreateDate"]

            age_days = (
                datetime.now(timezone.utc) - created_date
            ).days

            if status == "Active":
                if age_days >= 90:
                    findings.append({
                        "user": username,
                        "check": "Access Key Age",
                        "status": "FAIL",
                        "severity": "HIGH",
                        "message": (
                            f"Active access key is {age_days} days old: "
                            f"{access_key_id}"
                        )
                    })
                else:
                    findings.append({
                        "user": username,
                        "check": "Access Key Age",
                        "status": "PASS",
                        "severity": "NONE",
                        "message": (
                            f"Active access key is {age_days} days old"
                        )
                    })

    return findings

def check_password_policy():
    iam = boto3.client("iam")

    findings = []

    try:
        response = iam.get_account_password_policy()
        policy = response["PasswordPolicy"]

        checks = {
            "Minimum Password Length": policy.get("MinimumPasswordLength", 0) >= 14,
            "Require Uppercase": policy.get("RequireUppercaseCharacters", False),
            "Require Lowercase": policy.get("RequireLowercaseCharacters", False),
            "Require Numbers": policy.get("RequireNumbers", False),
            "Require Symbols": policy.get("RequireSymbols", False),
            "Prevent Password Reuse": policy.get("PasswordReusePreventionEnabled", False),
        }

        for check_name, passed in checks.items():
            if passed:
                findings.append({
                    "resource": "AWS Account",
                    "check": f"IAM Password Policy - {check_name}",
                    "status": "PASS",
                    "severity": "NONE",
                    "message": "Password policy requirement is enabled"
                })
            else:
                findings.append({
                    "resource": "AWS Account",
                    "check": f"IAM Password Policy - {check_name}",
                    "status": "FAIL",
                    "severity": "MEDIUM",
                    "message": "Password policy requirement is not enabled"
                })

    except iam.exceptions.NoSuchEntityException:
        findings.append({
            "resource": "AWS Account",
            "check": "IAM Password Policy",
            "status": "FAIL",
            "severity": "LOW",
            "message": "No custom IAM password policy is configured; AWS default policy applies"
        })

    return findings