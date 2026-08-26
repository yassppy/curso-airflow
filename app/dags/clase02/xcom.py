# Dag para trabajar con tareas XCom y no XCom


@dag(start_date=datetime(2026, 4, 1))
def etl_example():
    # Chain extract, transform, and load, assigning the result
    etl_result = load(transform(extract()))
    # Run send_report after the ETL tasks
    etl_result >> send_report()


etl_example()
