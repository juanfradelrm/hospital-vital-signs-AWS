import boto3
import sys

STACK_NAME = "practica7-firehose-stack"
REGION = "us-east-1"
TEMPLATE_FILE = "firehose.yaml"

def deploy_stack():
    cf = boto3.client("cloudformation", region_name=REGION)
    with open(TEMPLATE_FILE) as f:
        body = f.read()

    try:
        cf.create_stack(StackName=STACK_NAME, TemplateBody=body)
        cf.get_waiter("stack_create_complete").wait(StackName=STACK_NAME)
    except cf.exceptions.AlreadyExistsException:
        cf.update_stack(StackName=STACK_NAME, TemplateBody=body)
        cf.get_waiter("stack_update_complete").wait(StackName=STACK_NAME)

if __name__ == "__main__":
    deploy_stack()
    print("Despliegue del firehose completado.")