# Apache Airflow

**Apache Airflow** es una plataforma para **orquestar flujos de trabajo**.

> **No hace el trabajo directamente. Se encarga de organizar qué tarea se ejecuta, cuándo y en qué orden.**

### ¿Para qué sirve?

- 🔄 **ETL / ELT** → mover y transformar datos.
- 🤖 **Machine Learning** → automatizar procesos.
- ☁️ **Automatización** → ejecutar tareas programadas.

### 🧩 Componentes principales

| Componente        | Función                                    |
| ----------------- | ------------------------------------------ |
| **DAG**           | Define las tareas y su orden.              |
| **Scheduler**     | Decide cuándo ejecutar las tareas.         |
| **DAG Processor** | Lee y procesa los DAG escritos en Python.  |
| **Base de datos** | Guarda estados e historial.                |
| **Web UI / API**  | Permite monitorear y controlar los flujos. |
| **Workers**       | Ejecutan las tareas.                       |

### 🧠 En una frase

> **Airflow = organizar, programar y monitorear tareas automáticamente.**

**Clave:** Airflow **orquesta**, no procesa los datos por sí mismo.

## DAGs en Airflow

Dentro del DAG se definen las tareas (Tasks) que Airflow debe ejecutar y el orden o las dependencias entre ellas.

- DAG = flujo de trabajo. (Python)
- Task = una tarea dentro del flujo. (Otros servicios o lenguajes que necesitas)

### Ejecución del Dag

![dag](/assets/parte01.png)

### Ver el contenido de un dag

Es más fácil mirarlo desde la interfaz

|        **Parte 02**         |              **Parte 03**               |
| :-------------------------: | :-------------------------------------: |
| ![dag](/assets/parte03.png) | ![detalle del dag](/assets/parte02.png) |
