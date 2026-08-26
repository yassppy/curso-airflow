# Import the FileSensor class
from airflow.providers.standard.sensors.filesystem import FileSensor

# Set the file sensor to an alias
precheck = FileSensor(
    task_id="check_for_datafile",
    # Wait for this file to exist before continuing
    filepath="salesdata_ready.csv",
    timeout=300,
    mode="reschedule",
)
