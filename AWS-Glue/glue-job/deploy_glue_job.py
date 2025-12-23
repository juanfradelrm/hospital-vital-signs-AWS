import boto3
import sys

STACK_NAME = "practica7-glue-job-stack"
REGION = "us-east-1"
TEMPLATE_FILE = "glue-job.yaml"

def deploy_stack():
    cf = boto3.client("cloudformation", region_name=REGION)

    with open(TEMPLATE_FILE, "r") as template:
        body = template.read()

    try:
        cf.create_stack(StackName=STACK_NAME, TemplateBody=body)
        cf.get_waiter("stack_create_complete").wait(StackName=STACK_NAME)
    except cf.exceptions.AlreadyExistsException:
        cf.update_stack(StackName=STACK_NAME, TemplateBody=body)
        cf.get_waiter("stack_update_complete").wait(StackName=STACK_NAME)
    except Exception as e:
        print(f"Error desplegando el job de Glue: {e}")
        sys.exit(1)

if __name__ == "__main__":
    deploy_stack()
    print("Despliegue del job de Glue completado exitosamente.")