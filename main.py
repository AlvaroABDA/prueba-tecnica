import requests
import pandas as pd
from google.cloud import bigquery

PROJECT_ID = "prueba-tecnica-491317"
DATASET_ID = "SANDBOX_prueba_tecnica"
TABLE_ID = "api_data"
URL = "https://jsonplaceholder.typicode.com/posts"

class APIClient:
    def __init__(self, url):
        self.url = url

    def fetch_data(self, limit=100):
        response = requests.get(self.url)
        if response.status_code != 200:
            raise Exception("Error al llamar a la API")
        return response.json()[:limit]

class BigQueryLoader:
    def __init__(self, project_id, dataset_id, table_id):
        self.project_id = project_id
        self.dataset_id = dataset_id
        self.table_id = table_id
        self.client = None  # se inicializa luego

    def load_data(self, data):
        if self.client is None:
            self.client = bigquery.Client(project=self.project_id)  # se crea aquí
        df = pd.DataFrame(data)
        table_ref = f"{self.client.project}.{self.dataset_id}.{self.table_id}"
        job = self.client.load_table_from_dataframe(df, table_ref)
        job.result()
        print(f"Datos cargados en {table_ref}")

def run_main():
    api = APIClient(URL)
    data = api.fetch_data(100)
    bq = BigQueryLoader(PROJECT_ID, DATASET_ID, TABLE_ID)
    bq.load_data(data)