import json
import boto3

def lambda_handler(event, context):
    client = boto3.client('ec2', region_name='us-east-1')
    response = client.run_instances(
      ImageId='ami-0532be01f26a3de55',
      InstanceType='t3.micro',
      MinCount=1,
      MaxCount=1
    )
