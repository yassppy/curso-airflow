# Create the callback function
def alert_on_failure(context):
  dag_id = context["dag"].dag_id
  task_id = context["task_instance"].task_id
  print(f"Task {task_id} in Dag {dag_id} has failed.")

# Specify the Dag with a failure callback
@dag(dag_id='sales_etl_dag',
     on_failure_callback=alert_on_failure
)
def sales_etl_dag():
  get_sales_data() >> process_sales_data()

sales_etl_dag()
