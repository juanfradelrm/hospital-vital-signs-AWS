import boto3
import sys

STACK_NAME = "practica7-kinesis-stack"
REGION = "us-east-1"
TEMPLATE_FILE = "kinesis-stream.yaml"


def deploy_cloudformation_stack():
    cf_client = boto3.client("cloudformation", region_name=REGION)

    with open(TEMPLATE_FILE, "r") as template:
        template_body = template.read()

    try:
        cf_client.create_stack(
            StackName=STACK_NAME,
            TemplateBody=template_body
        )
        cf_client.get_waiter("stack_create_complete").wait(
            StackName=STACK_NAME
        )
    except cf_client.exceptions.AlreadyExistsException:
        cf_client.update_stack(
            StackName=STACK_NAME,
            TemplateBody=template_body
        )
        cf_client.get_waiter("stack_update_complete").wait(
            StackName=STACK_NAME
        )
    except Exception as e:
        print(f"Error al desplegar el stack de Kinesis: {e}")
        sys.exit(1)


def main():
    deploy_cloudformation_stack()
    print("Kinesis desplegado correctamente.")


if __name__ == "__main__":
    main()
