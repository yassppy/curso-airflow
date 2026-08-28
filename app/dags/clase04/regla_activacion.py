# Import TriggerRule
from airflow.utils.trigger_rule import TriggerRule


@dag(schedule="@daily", start_date=datetime(2026, 5, 1))
def etl_pipeline():

    # Trigger notify_on_failure when any upstream task fails
    @task(trigger_rule=TriggerRule.ONE_FAILED)
    def notify_on_failure(**context) -> None:
        dag_id = context["dag"].dag_id
        run_id = context["run_id"]
        print(
            f"ALERT: A task failed in DAG '{dag_id}', run '{run_id}'. Sending notification..."
        )

    # Set notify_on_failure downstream of both transform tasks
    [transform_users(), transform_orders()] >> notify_on_failure()


etl_pipeline()
