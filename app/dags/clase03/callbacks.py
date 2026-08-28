# Import the notifier
from airflow.providers.smtp.notifications.smtp import SmtpNotifier


# Add a success callback notifier
@dag(
    dag_id="sales_etl_dag",
    on_failure_callback=alert_on_failure,
    on_success_callback=SmtpNotifier(
        to="airflow_team@mycompany.com",
        from_email="airflow_production@mycompany.com",
        subject="sales_etl_dag run succeeded!",
    ),
)
def sales_etl_dag():
    get_sales_data() >> process_sales_data()


sales_etl_dag()
