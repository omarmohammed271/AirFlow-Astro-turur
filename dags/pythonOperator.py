from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime,timedelta   
from airflow.models import Variable 



default_args = {
    'owner':'omar',
    'retries':2,
    'retry_delay':timedelta(minutes=2)
}

def hello():
    print('Hello Everybody..............')

def introduce():
    name = Variable.get('name')
    print(f'Hello {name}')

with DAG(
    dag_id='python_dag',
    default_args=default_args,
    schedule = '* * * * *',
    start_date = datetime(2025,10,16), # (2024,10,16)
    catchup=False,
) as dag:
    t1 = PythonOperator(
        task_id = 'greating',
        python_callable=hello
       
    )
    t2 = PythonOperator(
        task_id = 'intorducing',
        python_callable=introduce,
        #  op_args=['Omar']
       
    )

    t1 >> t2



