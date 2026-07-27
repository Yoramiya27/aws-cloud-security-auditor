\# AWS Cloud Security Auditor



\## Internship Project Information



| Field             | Details                                                                                                                                           |

| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |

| \*\*Intern ID\*\*     : CITS7572                                                                                                                                          |

| \*\*Intern Name\*\*   : Joel Sujit                                                                                                                                        |

| \*\*Duration\*\*      : 4 Weeks                                                                                                                                           |

| \*\*Project Name\*\*  : AWS Cloud Security Auditor                                                                                                                        |

| \*\*Project Scope\*\* | Development of a Python-based AWS security auditing tool to identify common cloud security misconfigurations across IAM, S3, CloudTrail, and EC2. |







The project uses \*\*Boto3\*\*, the AWS SDK for Python, to inspect AWS resources and identify potentially insecure configurations. Findings are classified by status and severity and exported as a structured JSON security report.



\---



\## Project Overview



Cloud environments can contain security misconfigurations that are easy to overlook, such as:



\* IAM users without MFA

\* Old or unmanaged access keys

\* Weak IAM password policies

\* Publicly accessible S3 buckets

\* S3 buckets without encryption

\* Missing CloudTrail logging

\* EC2 security groups exposing administrative ports to the internet



This project automates several of these checks and produces a security audit report.



The goal was to gain practical experience with:



\* AWS security services

\* IAM security

\* Cloud storage security

\* Network access control

\* Cloud logging and monitoring

\* Python automation

\* AWS API integration

\* Security misconfiguration detection

\* Security remediation and verification



\---



\## Features



\### IAM Security



The auditor checks:



\* \*\*MFA configuration\*\*



&#x20; \* Detects whether MFA is enabled for the audited IAM user.



\* \*\*Access Key Age\*\*



&#x20; \* Checks the age of active access keys.



\* \*\*IAM Password Policy\*\*



&#x20; \* Checks whether a custom account password policy is configured.



\### S3 Security



The auditor checks:



\* \*\*Public Access Block\*\*



&#x20; \* Detects whether S3 public access protection is enabled.



\* \*\*Server-Side Encryption\*\*



&#x20; \* Verifies that S3 buckets have server-side encryption enabled.



\### CloudTrail Security



The auditor checks:



\* \*\*CloudTrail Logging\*\*



&#x20; \* Determines whether an actively logging CloudTrail trail is configured.



\### EC2 Security



The auditor checks:



\* \*\*Security Group Exposure\*\*



&#x20; \* Detects SSH port `22` exposed to `0.0.0.0/0`.

&#x20; \* Detects RDP port `3389` exposed to `0.0.0.0/0`.



Administrative ports exposed to the entire internet are classified as \*\*HIGH severity\*\*.



\---



\## Architecture



```text

&#x20;                AWS Cloud

&#x20;                   │

&#x20;                   ▼

&#x20;             Python Auditor

&#x20;                (Boto3)

&#x20;                   │

&#x20;      ┌────────────┼────────────┐

&#x20;      ▼            ▼            ▼

&#x20;     IAM           S3        CloudTrail

&#x20;      │            │            │

&#x20;      └────────────┼────────────┘

&#x20;                   │

&#x20;                   ▼

&#x20;                 EC2

&#x20;            Security Groups

&#x20;                   │

&#x20;                   ▼

&#x20;            Security Findings

&#x20;                   │

&#x20;                   ▼

&#x20;             JSON Report

```



\---



\## Technologies Used



| Technology     | Purpose                                  |

| -------------- | ---------------------------------------- |

| Python         | Application and auditing logic           |

| Boto3          | AWS API integration                      |

| AWS IAM        | Identity and access security auditing    |

| Amazon S3      | Storage security auditing                |

| AWS CloudTrail | Logging and auditing verification        |

| Amazon EC2     | Security group/network exposure auditing |

| Git            | Version control                          |

| GitHub         | Source code hosting                      |



\---



\## Project Structure



```text

aws-cloud-security-auditor/

│

├── checks/

│   ├── iam\_checks.py

│   ├── s3\_checks.py

│   ├── cloudtrail\_checks.py

│   └── ec2\_checks.py

│

├── reports/

│

├── main.py

├── reporting.py

├── requirements.txt

├── .gitignore

└── README.md

```



\### Module Responsibilities



\*\*`main.py`\*\*



Coordinates the audit process and executes the security checks.



\*\*`checks/iam\_checks.py`\*\*



Contains IAM-related security checks.



\*\*`checks/s3\_checks.py`\*\*



Contains S3 security checks such as public access protection and encryption.



\*\*`checks/cloudtrail\_checks.py`\*\*



Checks whether CloudTrail is configured and actively logging.



\*\*`checks/ec2\_checks.py`\*\*



Checks EC2 security groups for publicly exposed administrative ports.



\*\*`reporting.py`\*\*



Processes audit findings and generates the JSON security report.



\---



\## AWS Setup



The auditor requires AWS credentials with permissions to read the security configurations being audited.



For development, an IAM user was configured specifically for this project rather than using the AWS root account.



The AWS CLI was configured locally using:



```bash

aws configure

```



The configured identity was verified with:



```bash

aws sts get-caller-identity

```



Example:



```text

{

&#x20;   "UserId": "...",

&#x20;   "Account": "...",

&#x20;   "Arn": "arn:aws:iam::ACCOUNT\_ID:user/cloud-security-auditor"

}

```



\### Security Note



AWS credentials should \*\*never\*\* be committed to GitHub.



This project uses `.gitignore` to prevent local credential files, virtual environments, Python cache files, and generated reports from being committed.



\---



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/aws-cloud-security-auditor.git

cd aws-cloud-security-auditor

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the virtual environment



On Windows PowerShell:



```powershell

.venv\\Scripts\\Activate.ps1

```



If PowerShell blocks script execution, the execution policy may need to be adjusted for the current user/session.



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure AWS credentials



```bash

aws configure

```



Verify the credentials:



```bash

aws sts get-caller-identity

```



\---



\## Running the Auditor



Run:



```bash

python main.py

```



The auditor performs the configured security checks and displays the results in the terminal.



Example:



```text

AWS CLOUD SECURITY AUDITOR

==================================================



IAM MFA AUDIT

\--------------------------------------------------

User: cloud-security-auditor

Check: MFA

Status: PASS

Severity: NONE

Message: MFA is enabled

\--------------------------------------------------



S3 PUBLIC ACCESS AUDIT

\--------------------------------------------------

Resource: cloud-security-auditor-test-2026

Check: S3 Public Access Block

Status: PASS

Severity: NONE

Message: All public access block settings are enabled

\--------------------------------------------------



CLOUDTRAIL AUDIT

\--------------------------------------------------

Resource: management-events

Check: CloudTrail Logging

Status: PASS

Severity: NONE

Message: CloudTrail trail is actively logging

\--------------------------------------------------

```



\---



\## JSON Security Report



The auditor also generates structured JSON findings containing information such as:



\* Scan timestamp

\* Total checks

\* Passed checks

\* Failed checks

\* Severity levels

\* AWS resources

\* Security check names

\* Findings and messages



Example:



```json

{

&#x20;   "summary": {

&#x20;       "total\_checks": 9,

&#x20;       "passed": 8,

&#x20;       "failed": 1,

&#x20;       "high": 0,

&#x20;       "medium": 0,

&#x20;       "low": 1

&#x20;   }

}

```



\---



\## Security Testing



The project was tested using both secure and intentionally insecure AWS configurations.



\### Test 1 — IAM MFA



A test IAM user was configured with MFA.



Result:



```text

Status: PASS

Severity: NONE

Message: MFA is enabled

```



\### Test 2 — S3 Public Access



S3 Public Access Block settings were tested.



Result:



```text

Status: PASS

Severity: NONE

Message: All public access block settings are enabled

```



\### Test 3 — S3 Encryption



Server-side encryption was verified on the test buckets.



Result:



```text

Status: PASS

Severity: NONE

Message: Server-side encryption is enabled

```



\### Test 4 — CloudTrail



A CloudTrail trail was configured and logging was verified.



Result:



```text

Status: PASS

Severity: NONE

Message: CloudTrail trail is actively logging

```



\### Test 5 — EC2 Security Group Exposure



An intentionally insecure security group was created for testing.



The following inbound rule was configured:



```text

Protocol: TCP

Port: 22

Source: 0.0.0.0/0

```



This represents SSH access exposed to the entire internet.



The auditor successfully detected the configuration:



```text

Check: EC2 Security Group - SSH

Status: FAIL

Severity: HIGH

Message: SSH port 22 is open to the internet

```



The insecure rule was then removed.



After remediation, the auditor was run again and returned:



```text

Check: EC2 Security Groups

Status: PASS

Severity: NONE

Message: No SSH or RDP security groups are exposed to the internet

```



This demonstrated a complete:



```text

Detect → Remediate → Verify

```



security workflow.



\---



\## Example Security Summary



During testing, the auditor produced results similar to:



```text

9 checks

8 PASS

1 FAIL

0 HIGH

0 MEDIUM

1 LOW

```



The remaining LOW finding was related to the absence of a custom IAM account password policy.



\---



\## Security Severity Model



| Severity | Meaning                            |

| -------- | ---------------------------------- |

| NONE     | Security control passed            |

| LOW      | Minor configuration weakness       |

| MEDIUM   | Security issue requiring attention |

| HIGH     | Significant security exposure      |



Severity is assigned by the auditor based on the security impact of the detected configuration.



\---



\## Security Considerations



This project is designed for \*\*authorized AWS environments only\*\*.



Before running the auditor:



\* Use an AWS account you own or are authorized to assess.

\* Avoid using the AWS root account for application access.

\* Never commit AWS credentials.

\* Use least-privilege IAM permissions where possible.

\* Remove intentionally insecure test configurations after testing.

\* Monitor AWS usage and resources to avoid unnecessary charges.



\---



\## What I Learned



Through this project, I gained practical experience with:



\* AWS IAM security controls

\* MFA and access key auditing

\* S3 security configuration

\* S3 public access protection

\* Server-side encryption

\* CloudTrail logging

\* EC2 security groups

\* Network exposure analysis

\* Python AWS API integration using Boto3

\* JSON security reporting

\* Git and GitHub

\* Security misconfiguration detection

\* Security remediation and verification



The project also helped connect cloud infrastructure concepts with practical \*\*Cloud Security and DevSecOps\*\* workflows.



\---



\## Future Improvements



Possible future enhancements include:



\* Additional IAM security checks

\* S3 bucket policy analysis

\* IAM least-privilege analysis

\* EBS encryption checks

\* RDS security checks

\* VPC configuration auditing

\* Better HTML reporting

\* Automated CI/CD testing

\* Additional compliance mappings

\* Support for multiple AWS profiles/accounts



\---



\## Disclaimer



This project is intended for educational purposes and authorized security auditing.



Only run security checks against AWS resources and accounts for which you have permission to perform security assessments.



