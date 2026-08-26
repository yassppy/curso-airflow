@dag(
    dag_id="analytics_dag",
    start_date=datetime(2026, 3, 1),
)
def analytics_dag():
    # Run cleanup before consolidate
    cleanup() >> consolidate()
    # Run consolidate before push_data
    consolidate() >> push_data()


analytics_dag()
