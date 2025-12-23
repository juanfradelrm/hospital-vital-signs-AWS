import sys
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql.functions import avg
from awsglue.dynamicframe import DynamicFrame

# Argumentos del job
args = getResolvedOptions(sys.argv, ['JOB_NAME'])

# Contextos de Spark y Glue
sc = SparkContext()
glueContext = GlueContext(sc)

# Leer datos desde el Data Catalog de Glue
dynamic_frame = glueContext.create_dynamic_frame.from_catalog(
    database="practica7_glue_db",
    table_name="hospital_raw"
)

# Convertir a DataFrame para facilitar transformaciones
df = dynamic_frame.toDF()

# Agregación: media del valor por paciente y tipo de medición
aggregated_df = df.groupBy(
    "id_paciente",
    "tipo_medicion"
).agg(
    avg("valor").alias("valor_medio")
)

# Volver a DynamicFrame
output_dynamic_frame = DynamicFrame.fromDF(
    aggregated_df,
    glueContext,
    "output_dynamic_frame"
)

# Escritura de los datos procesados en S3
glueContext.write_dynamic_frame.from_options(
    frame=output_dynamic_frame,
    connection_type="s3",
    connection_options={
        "path": "s3://cn-practica7-juanfrancisco-2025/processed/",
        "partitionKeys": ["id_paciente"]
    },
    format="json"
)
