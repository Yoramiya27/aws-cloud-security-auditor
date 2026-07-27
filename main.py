from checks.iam_checks import check_iam_mfa, check_access_keys, check_password_policy
from checks.s3_checks import check_s3_public_access, check_s3_encryption
from checks.cloudtrail_checks import check_cloudtrail
from checks.ec2_checks import check_ec2_security_groups
from reporting import generate_json_report


def display_findings(title, findings):
    print(f"\n{title}")
    print("-" * 50)

    for finding in findings:
        print(f"Resource: {finding.get('resource', finding.get('user'))}")
        print(f"Check: {finding['check']}")
        print(f"Status: {finding['status']}")
        print(f"Severity: {finding['severity']}")
        print(f"Message: {finding['message']}")
        print("-" * 50)


def main():
    print("=" * 50)
    print("AWS CLOUD SECURITY AUDITOR")
    print("=" * 50)

    mfa_findings = check_iam_mfa()
    access_key_findings = check_access_keys()
    s3_findings = check_s3_public_access()
    s3_encryption_findings = check_s3_encryption()
    password_findings = check_password_policy()
    cloudtrail_findings = check_cloudtrail()
    ec2_findings = check_ec2_security_groups()
    all_findings = (
        mfa_findings
        + access_key_findings
        + password_findings
        + s3_findings
        + s3_encryption_findings
        + cloudtrail_findings
        + ec2_findings
    )

    display_findings("IAM MFA AUDIT", mfa_findings)
    display_findings("IAM ACCESS KEY AUDIT", access_key_findings)
    display_findings("IAM PASSWORD POLICY AUDIT", password_findings)
    display_findings("S3 PUBLIC ACCESS AUDIT", s3_findings)
    display_findings("S3 ENCRYPTION AUDIT", s3_encryption_findings)
    display_findings("CLOUDTRAIL AUDIT", cloudtrail_findings)
    display_findings("EC2 SECURITY GROUP AUDIT", ec2_findings)

    report_path = generate_json_report(all_findings)

    print("\nREPORT")
    print("-" * 50)
    print(f"JSON report generated: {report_path}")


if __name__ == "__main__":
    main()