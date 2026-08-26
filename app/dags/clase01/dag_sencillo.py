# Import the dag object
from airflow.sdk import dag


# Define the Dag attributes
@dag(
    dag_id="example_etl",
    start_date=datetime(2026, 3, 1),
)
def example_etl():
    pass


# Run the Dag
example_etl()
