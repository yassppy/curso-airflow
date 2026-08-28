# Import the proper library to read Variables
from airflow.sdk import Variable


@dag(dag_id="process_sales", start_date=datetime(2026, 4, 15))
def process_sales():
    @task()
    def parse_file():
        # Get the output file location, otherwise default to "/home"
        output_path = Variable.get("Output_Path", default="/home")
        # Logging only currently - processing to be added later
        print(f"File parsed and saved to {output_path}/sales_report.pdf")

    parse_file()


process_sales()
