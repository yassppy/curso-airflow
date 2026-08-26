## Utilizar el shell para listar los dags, entre otras cosas que se pueden realizar
repl:~$ airflow dags list

## Obtener más información sobre los distintos subcomandos
repl:~$ airflow

## Obtener información especifica sobre algún subcomando airflow [subcomando] -h
repl:~$ airflow tasks -h

## Ejecución de prueba comienza del dag hacia la tarea
repl:~$ airflow tasks test etl_pipeline download_file
