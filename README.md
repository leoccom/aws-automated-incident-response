# Automated Cloud Incident Response Pipeline

## Objective
Architected and deployed a serverless security automation pipeline in AWS to detect, alert, and instantly mitigate malicious network traffic targeting cloud infrastructure. This project demonstrates automated incident response with zero human intervention.

## Architecture & Workflow
1. **Threat Detection:** AWS GuardDuty continuously monitors VPC Flow Logs and detects anomalous behavior (e.g., SSH Brute Force attacks).
2. **Event Routing:** Amazon EventBridge intercepts the GuardDuty finding and triggers a serverless execution.
3. **Automated Response:** An AWS Lambda function (Python/Boto3) parses the event JSON to extract the attacker's IP address.
4. **Network Isolation:** Lambda dynamically updates the VPC Network Access Control List (NACL) by injecting a unique `Deny` rule for the malicious IP.
5. **Security Alerting:** Amazon SNS immediately dispatches a formatted email alert to the security team containing the incident details.

## Technologies Used
* **Cloud:** AWS (EC2, GuardDuty, EventBridge, Lambda, SNS, IAM, VPC/NACLs)
* **Language:** Python 3.x
* **SDK:** AWS Boto3

## Proof of Execution

### 1. Threat Detection (GuardDuty)
GuardDuty successfully identifies an active SSH Brute Force attack targeting an EC2 instance.
![GuardDuty Finding](images/Screenshot%202026-03-22%20at%203.41.29%E2%80%AFAM.png)

### 2. Automated Parsing (CloudWatch)
EventBridge routes the finding to Lambda. The Python script successfully parses the deeply nested JSON payload to isolate the malicious IP address (`198.51.100.14`).
![CloudWatch Logs](images/Screenshot%202026-03-22%20at%203.42.39%E2%80%AFAM.png)

### 3. Network Isolation (VPC NACL)
The script uses the Boto3 EC2 client to dynamically generate a unique rule number (e.g., Rule 12419) and applies a `Deny` rule to the VPC's Network ACL, instantly blocking the attacker from the subnet.
![NACL Rules](images/Screenshot%202026-03-22%20at%203.43.32%E2%80%AFAM.png)

### 4. Security Alerting (SNS)
Once the threat is mitigated, the script triggers an SNS topic to dispatch a real-time forensic email alert to the administrative team.
![SNS Email Alert](images/Screenshot%202026-03-22%20at%203.44.24%E2%80%AFAM.png)

## Core Python Logic
The automation script leverages the `boto3` SDK to interact with AWS services programmatically:
* Parses GuardDuty JSON to isolate `remoteIpDetails`.
* Utilizes `random.randint` to dynamically assign unique rule numbers to the NACL to prevent `NetworkAclEntryAlreadyExists` collisions during concurrent attacks.
* Executes `create_network_acl_entry` to block the CIDR block at the subnet level.
* Executes `sns.publish` to route the forensic summary.