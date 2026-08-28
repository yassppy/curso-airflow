# 🚀 Curso de Apache Airflow

Esto es lo que aprendi durante el curso de **Apache Airflow** para orquestar flujos de trabajo, la desventaja es que es muy pesado, hoy en día Databricks esta ganando mucho terreno.

## 📝 Resumen de Aprendizaje

- **Orquestación:** Airflow no realiza el procesamiento pesado de los datos, sino que **orquesta** (organiza, programa y monitorea) la ejecución de tareas.
- **Estructura DAG:** Todo flujo de trabajo se define en Python como un Grafo Acíclico Dirigido (DAG).
- **Operadores y Tareas:** Uso de decoradores como `@task` y `@task.bash` para simplificar la creación de flujos de trabajo dinámicos.
- **Control y Robustez:** Configuración de alertas, callbacks, plantillas Jinja, reglas de activación (_Trigger Rules_) y ramificaciones (_Branching_).

## 🔗 Recursos

- **Curso Original:** [Introduction to Apache Airflow in Python (DataCamp)](https://app.datacamp.com/learn/courses/introduction-to-apache-airflow-in-python)
