from google.cloud import bigquery

PROJECT_ID = "prueba-tecnica-491317"

# SQL actualizado con el nombre correcto del dataset
sql = """
CREATE OR REPLACE TABLE `prueba-tecnica-491317.INTEGRATION_prueba_tecnica.integration_prueba_tecnica` AS
SELECT DISTINCT
    id,
    userId,
    title,
    body,
    CURRENT_DATE() AS fecha_ejecucion
FROM `prueba-tecnica-491317.SANDBOX_prueba_tecnica.api_data`;
"""

def execute():
    client = bigquery.Client(project=PROJECT_ID)
    query_job = client.query(sql)
    query_job.result()
    print("Transformación completada en INTEGRATION_prueba_tecnica.integration_prueba_tecnica (sin DML)")