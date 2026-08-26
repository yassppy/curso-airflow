@dag(dag_id="analytics_dag", start_date=datetime(2026, 1, 1))
def analytics_dag():
    # Specify a Bash task
    @task.bash
    def cleanup_task():
        return "cleanup.sh"

    # Run the task
    cleanup_task()


analytics_dag()
