import boto3


def check_s3_public_access():
    s3 = boto3.client("s3")

    findings = []

    response = s3.list_buckets()

    for bucket in response["Buckets"]:
        bucket_name = bucket["Name"]

        try:
            public_access = s3.get_public_access_block(
                Bucket=bucket_name
            )

            config = public_access["PublicAccessBlockConfiguration"]

            settings = [
                config.get("BlockPublicAcls", False),
                config.get("IgnorePublicAcls", False),
                config.get("BlockPublicPolicy", False),
                config.get("RestrictPublicBuckets", False),
            ]

            if all(settings):
                findings.append({
                    "resource": bucket_name,
                    "check": "S3 Public Access Block",
                    "status": "PASS",
                    "severity": "NONE",
                    "message": "All public access block settings are enabled"
                })
            else:
                findings.append({
                    "resource": bucket_name,
                    "check": "S3 Public Access Block",
                    "status": "FAIL",
                    "severity": "HIGH",
                    "message": "One or more public access block settings are disabled"
                })

        except s3.exceptions.NoSuchPublicAccessBlockConfiguration:
            findings.append({
                "resource": bucket_name,
                "check": "S3 Public Access Block",
                "status": "FAIL",
                "severity": "HIGH",
                "message": "No public access block configuration found"
            })

    return findings

def check_s3_encryption():
    s3 = boto3.client("s3")

    findings = []

    response = s3.list_buckets()

    for bucket in response["Buckets"]:
        bucket_name = bucket["Name"]

        try:
            encryption = s3.get_bucket_encryption(
                Bucket=bucket_name
            )

            rules = encryption["ServerSideEncryptionConfiguration"]["Rules"]

            if rules:
                findings.append({
                    "resource": bucket_name,
                    "check": "S3 Encryption",
                    "status": "PASS",
                    "severity": "NONE",
                    "message": "Server-side encryption is enabled"
                })

        except s3.exceptions.ServerSideEncryptionConfigurationNotFoundError:
            findings.append({
                "resource": bucket_name,
                "check": "S3 Encryption",
                "status": "FAIL",
                "severity": "HIGH",
                "message": "Server-side encryption is not configured"
            })

    return findings