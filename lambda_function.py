import json, boto3, random

def lambda_handler(event, context):
    # Check the structure of `event`
    print(event)

    # Isolate and save the attacker's IP address into a variable
    ec2_client = boto3.client('ec2')
    sns_client = boto3.client('sns')

    # Find the bad guy's IP
    finding = event['detail']

    # Extract Remote IP if it's a network connection finding
    if 'networkConnectionAction' in finding['service']['action']:
        bad_ip = finding['service']['action']['networkConnectionAction']['remoteIpDetails']['ipAddressV4']
        print(f"Malicious IP: {bad_ip}")

    target_cidr = bad_ip + "/32"

    ec2_client.create_network_acl_entry(
        NetworkAclId='acl-02309ac3533c3103a',
        RuleNumber=random.randint(100, 32000),
        Protocol='6',
        RuleAction='deny',
        CidrBlock=target_cidr,
        Egress=False,
        PortRange={'From': 22, 'To': 22}
    )

    sns_client.publish(
        TopicArn="arn:aws:sns:us-east-2:333458495449:GuardDuty-Threat-Alerts",
        Message=f"Blocked IP address {bad_ip} at {event["time"]}",
    )

    # TODO implement
    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }
