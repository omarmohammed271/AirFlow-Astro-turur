from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from datetime import datetime,timedelta   
from airflow.models import Variable 



default_args = {
    'owner':'omar',
    'retries':2,
    'retry_delay':timedelta(minutes=2)
}

with DAG(
    dag_id = 'sql_operator',
    default_args=default_args,
    start_date = datetime(2025,10,16),
    schedule = '* * * * *',
    catchup = False
) as dag:
    create_table = PostgresOperator(
        task_id = 'create_table',
        postgres_conn_id = 'my_database',
        sql = """CREATE TABLE IF NOT EXISTS customers (
            customer_id SERIAL PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            bith_date DATE  NOT NULL); """

    )
    insert_one = PostgresOperator(
        task_id = 'insert_one',
        postgres_conn_id = 'my_database',
        sql = '/sql/insert.sql'
    )
    insert_two = PostgresOperator(
        task_id = 'insert_two',
        postgres_conn_id = 'my_database',
        sql = '/sql/insert2.sql'
    )

    create_table >> [insert_one,insert_two ]

