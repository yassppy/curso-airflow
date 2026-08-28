@dag(start_date=datetime(2026, 5, 1), schedule="@monthly")
def process_yearly_expenses():
    # Create a function to determine if years are different
    @task.branch
    def year_check(ds, prev_data_interval_start_success):
        current_year = int(ds[0:4])
        previous_year = int(prev_data_interval_start_success[0:4])
        if current_year == previous_year:
            return "current_year_task"
        else:
            return "new_year_task"

    # Define the dependencies
    branch_task >> current_year_task
    branch_task >> new_year_task
