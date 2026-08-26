@dag(
    dag_id="update_dataflows",
    # Set to November 1, 2025
    start_date=datetime(2025, 11, 1),
    # Every Wednesday at 12:30pm
    schedule="30 12 * * 3",
)
def update_dataflows():
    @task
    def pull_source_data():
        pass


update_dataflows()
