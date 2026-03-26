from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator
from airflow.models import BaseOperator

#  NOTA IMPORTANTE: Esto es un codigo de muestra, esto requeriria un despliegue en Docker.
#  No está pensado para entornos locales


# -------------------------
# 1) Argumentos por defecto
# -------------------------
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2020, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

# -------------------------
# 4) Operador personalizado TimeDiff
# -------------------------
class TimeDiffOperator(BaseOperator):
    def __init__(self, diff_date: datetime, **kwargs):
        super().__init__(**kwargs)
        self.diff_date = diff_date

    def execute(self, context):
        now = datetime.utcnow()
        diff = now - self.diff_date
        self.log.info(f"Diferencia entre {self.diff_date} y ahora ({now}) = {diff}")
        return diff

# -------------------------
# Funciones reales del pipeline
# -------------------------
def carga_main():
    import main
    main.run_main()

def transformacion_tratamiento():
    import tratamiento
    tratamiento.execute()

# -------------------------
# DAG
# -------------------------
with DAG(
    dag_id='test',
    schedule='0 9 * * *',  # 👈 ahora a las 09:00 UTC
    default_args=default_args,
    catchup=False
) as dag:

    # -------------------------
    # 2) Start / End
    # -------------------------
    start = EmptyOperator(task_id='start')
    end = EmptyOperator(task_id='end')

    # -------------------------
    # Tareas reales (pipeline)
    # -------------------------
    carga = PythonOperator(
        task_id='carga_sandbox',
        python_callable=carga_main
    )

    transformacion = PythonOperator(
        task_id='transformacion_integration',
        python_callable=transformacion_tratamiento
    )

    # Flujo principal REAL
    start >> carga >> transformacion >> end

    # -------------------------
    # 3) Dummy tasks N tareas
    # -------------------------
    N = 6
    tasks = {}

    for n in range(1, N + 1):
        task_id = f"task_{n}"
        tasks[n] = EmptyOperator(task_id=task_id)

        if n % 2 == 0:
            for i in range(1, n, 2):
                tasks[i] >> tasks[n]

    # -------------------------
    # 4) Tarea TimeDiff
    # -------------------------
    diff_task = TimeDiffOperator(
        task_id='time_diff',
        diff_date=datetime(2020, 1, 1)
    )

    # Lo metemos en el flujo también
    start >> diff_task >> end

    # Conectar tasks al final
    for t in tasks.values():
        t >> end




# -------------------------
# 5) Comentario sobre Hooks y Conexiones
# -------------------------
"""
Una Conexión (Connection) es el acceso al propio servicio: 
la información que permite entrar (usuario, contraseña, token, host, etc.). 
Un Hook es la petición que hago al servicio: 
Es la petición especifica para el serivicio, que quiero o necesito, por ejemplo: hacer una extracción o una consulta.
"""