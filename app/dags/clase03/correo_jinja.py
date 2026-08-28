# Add a notification when successful, including date in the subject
@dag(
    start_date=datetime(2026, 4, 30),
    on_success_callback=SmtpNotifier(
        from_email="airflow@mycompany.com",
        to="alerts@mycompany.com",
        subject="Sales update successfully processed for {{ ds }}",
    ),
)
def sales_update():
    pull_sales_data() >> generate_sales_report()


sales_update()
