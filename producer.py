import json
import time
import random
import datetime
import boto3

STREAM_NAME = "practica7-stream"
REGION = "us-east-1"

kinesis_client = boto3.client("kinesis", region_name=REGION)

PACIENTES = ["PAC-1001", "PAC-1002", "PAC-1003"]
TIPOS_MEDICION = {
    "frecuencia_cardiaca": (60, 100),
    "presion_sistolica": (90, 140),
    "saturacion_oxigeno": (90, 100)
}

def generate_record():
    tipo = random.choice(list(TIPOS_MEDICION.keys()))
    rango = TIPOS_MEDICION[tipo]

    record = {
        "id_paciente": random.choice(PACIENTES),
        "tipo_medicion": tipo,
        "valor": random.randint(rango[0], rango[1]),
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    }
    return record

def run_producer():
    while True:
        record = generate_record()
        print(f"Enviando registro: {record}")
        kinesis_client.put_record(
            StreamName=STREAM_NAME,
            Data=json.dumps(record),
            PartitionKey=record["id_paciente"]
        )
        time.sleep(0.1)

if __name__ == "__main__":
    run_producer()
