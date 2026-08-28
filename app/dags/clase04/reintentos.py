@dag(schedule="@daily", start_date=datetime(2026, 5, 1))
def etl_pipeline():

    # Set retries and retry delay on extract_data
    @task(retries=3, retry_delay=timedelta(minutes=10))
    def extract_data():
        print("Extracting data from source...")

    @task()
    def process_source_data():
        print("Now processing data...")

    extract_data() >> process_source_data()


etl_pipeline()
