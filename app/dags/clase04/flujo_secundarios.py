# Import TriggerDagRunOperator
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator


@dag(start_date=datetime(2026, 1, 1))
def parent_orchestrator_dag():

    # Trigger child_pipeline and wait for it to complete
    trigger_child = TriggerDagRunOperator(
        task_id="trigger_child_pipeline",
        trigger_dag_id="child_pipeline",
        wait_for_completion=True,
        poke_interval=30,
        conf={"source": "s3://my-bucket/raw/"},
    )

    validate() >> trigger_child >> post_trigger_summary()


parent_orchestrator_dag()
