import boto3


def check_ec2_security_groups():
    ec2 = boto3.client("ec2")

    findings = []

    response = ec2.describe_security_groups()

    for security_group in response["SecurityGroups"]:
        group_id = security_group["GroupId"]
        group_name = security_group["GroupName"]

        for permission in security_group["IpPermissions"]:
            protocol = permission.get("IpProtocol")
            from_port = permission.get("FromPort")
            to_port = permission.get("ToPort")

            for ip_range in permission.get("IpRanges", []):
                cidr = ip_range.get("CidrIp")

                if cidr == "0.0.0.0/0":

                    if from_port == 22 or to_port == 22:
                        findings.append({
                            "resource": group_id,
                            "check": "EC2 Security Group - SSH",
                            "status": "FAIL",
                            "severity": "HIGH",
                            "message": (
                                f"SSH port 22 is open to the internet "
                                f"in security group {group_name}"
                            )
                        })

                    elif from_port == 3389 or to_port == 3389:
                        findings.append({
                            "resource": group_id,
                            "check": "EC2 Security Group - RDP",
                            "status": "FAIL",
                            "severity": "HIGH",
                            "message": (
                                f"RDP port 3389 is open to the internet "
                                f"in security group {group_name}"
                            )
                        })

    if not findings:
        findings.append({
            "resource": "AWS Account",
            "check": "EC2 Security Groups",
            "status": "PASS",
            "severity": "NONE",
            "message": "No SSH or RDP security groups are exposed to the internet"
        })

    return findings