# AWS Hospital Vital Signs Pipeline

Este repositorio contiene la implementación completa de una arquitectura en AWS para
la ingesta, el procesamiento y el almacenamiento de datos simulados de constantes
vitales hospitalarias. El proyecto ha sido desarrollado como parte de una práctica
académica de la asignatura Computación en la Nube.

El sistema simula dispositivos médicos que generan mediciones de constantes vitales,
ingiere los datos en tiempo real, los procesa mediante servicios gestionados de AWS y
almacena tanto los datos sin procesar como los datos procesados en Amazon S3.


## Descripción de la arquitectura

La arquitectura implementada sigue un modelo típico de procesamiento de datos en
streaming y por lotes, utilizando los siguientes servicios de Amazon Web Services:

- Amazon Kinesis Data Streams para la ingesta de datos en tiempo real
- Amazon Kinesis Data Firehose para la entrega y transformación de los datos
- AWS Lambda para la transformación ligera de los registros
- Amazon S3 para el almacenamiento de datos sin procesar y procesados
- AWS Glue (Crawler y Job ETL) para la catalogación y el procesamiento de los datos

El sistema cubre el ciclo completo de vida de los datos, desde su generación hasta la
obtención de los resultados procesados.


## Flujo de datos

1. Un productor desarrollado en Python simula dispositivos hospitalarios generando
   mediciones de constantes vitales.
2. Los datos se ingieren en tiempo real mediante Amazon Kinesis Data Streams.
3. Amazon Kinesis Data Firehose consume el stream e invoca una función AWS Lambda
   para enriquecer los registros con metadatos de procesamiento.
4. Los datos sin procesar se almacenan en Amazon S3, organizados por fecha de
   procesamiento.
5. Un crawler de AWS Glue analiza los datos almacenados y crea automáticamente
   las tablas correspondientes en el catálogo de datos.
6. Un trabajo ETL de AWS Glue procesa la información, genera agregaciones y almacena
   los resultados en una ubicación separada de Amazon S3 destinada a los datos
   procesados.


## Despliegue

El despliegue de la infraestructura se realiza mediante plantillas de AWS CloudFormation
y scripts de despliegue desarrollados en Python.

Cada componente principal (S3, Kinesis, Firehose, Glue Crawler y Glue Job) se despliega
como un stack independiente, lo que facilita la gestión, el mantenimiento y la
depuración de la infraestructura.


## Notas

- Este proyecto tiene fines académicos y experimentales.
- El volumen de datos y la frecuencia de ejecución se han mantenido bajos para
  minimizar los costes.
- No se incluyen credenciales ni información sensible en el repositorio.


## Autor

Juan Francisco del Rosario Machín

Grado en Ingeniería Informática  
Universidad de Las Palmas de Gran Canaria
