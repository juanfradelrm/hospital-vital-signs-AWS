import boto3
import sys

STACK_NAME = "practica7-s3-stack"
REGION = "us-east-1"
BUCKET_NAME = "cn-practica7-juanfrancisco-2025"
TEMPLATE_FILE = "s3-bucket.yaml"


def deploy_cloudformation_stack():
    cf_client = boto3.client("cloudformation", region_name=REGION)

    with open(TEMPLATE_FILE, "r") as template:
        template_body = template.read()

    try:
        cf_client.create_stack(
            StackName=STACK_NAME,
            TemplateBody=template_body,
            Capabilities=["CAPABILITY_NAMED_IAM"]
        )
        waiter = cf_client.get_waiter("stack_create_complete")
        waiter.wait(StackName=STACK_NAME)
    except cf_client.exceptions.AlreadyExistsException:
        cf_client.update_stack(
            StackName=STACK_NAME,
            TemplateBody=template_body,
            Capabilities=["CAPABILITY_NAMED_IAM"]
        )
        waiter = cf_client.get_waiter("stack_update_complete")
        waiter.wait(StackName=STACK_NAME)
    except Exception as e:
        print(f"Error al desplegar el stack: {e}")
        sys.exit(1)


def create_bucket_structure():
    s3_client = boto3.client("s3", region_name=REGION)

    prefixes = [
        "raw/",
        "processed/",
        "config/",
        "scripts/"
    ]

    for prefix in prefixes:
        s3_client.put_object(Bucket=BUCKET_NAME, Key=prefix)

    print(f"Estructura de carpetas creada en el bucket {BUCKET_NAME}.")


def main():
    deploy_cloudformation_stack()
    create_bucket_structure()


if __name__ == "__main__":
    main()
