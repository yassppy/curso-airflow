# Airflow Avanzado: Alertas, Jinja y Depuración

---

## 1. Supervisión, Alertas y Callbacks 🚨

**¿Qué es un Callback?**
Es una función que le dices a Airflow que ejecute **automáticamente** cuando a una tarea o DAG le pasa algo.

```text
Tarea/DAG cambia de estado  ──>  Airflow dispara la función  ──>  ¡Te enteras de todo!

```

---

### 💡 Tipos de Callbacks más usados

- **`on_failure_callback`**: Se activa si la tarea o el DAG **fallan**.
- **`on_success_callback`**: Se activa si todo sale **bien**.
- **`on_retry_callback`**: Se activa justo antes de un **reintento**.

---

### 📦 El objeto `context` (La mochila de información)

Cada función callback **debe** recibir un diccionario llamado `context`. Ahí viene toda la data del evento:

- `dag_id`
- `task_id`
- `logical_date` _(cuándo inició)_

---

### 📢 Notifiers: Avisa a tus apps externas

En vez de programar un envío de correo desde cero, usas **Notifiers**:

- **`SmtpNotifier`**: Envía un correo electrónico automático si algo falla.
- **`SlackNotifier`**: Te manda la alerta directamente a un canal de Slack.
- **Otros**: Integración lista con PagerDuty u OpsGenie.

---

### 📜 Audit Log (El chismoso del sistema)

En la interfaz de Airflow existe el **Registro de Auditoría**, donde queda guardado todo lo que pasa en tu sistema con fecha y hora.

---

## 2. Plantillas con Jinja 🧬

**¿Qué es Jinja?**
Es un motor de plantillas que te permite meter **variables dinámicas** en tus DAGs usando llaves dobles: `{{ ... }}`.

Funciona parecido a un _f-string_ en Python, pero directo sobre archivos de texto o parámetros de Airflow.

---

### 🛠️ Variables mágicas de Jinja

| Variable Jinja              | ¿Para qué sirve?                  | Ejemplo de resultado               |
| --------------------------- | --------------------------------- | ---------------------------------- |
| **`ds`**                    | Fecha de ejecución formateada.    | `"2026-04-30"`                     |
| **`logical_date.year`**     | Obtiene solo el año de ejecución. | `2026`                             |
| **`macros.ds_add(ds, -1)`** | Resta o suma días a la fecha.     | `"2026-04-29"` _(el día anterior)_ |

---

### 📄 Ejemplo práctico: Rutas dinámicas

¿Quieres leer el archivo del día anterior en un `FileSensor` sin cambiar el código a mano?

```text
Ruta con Jinja: /data/{{ macros.ds_add(ds, -1) }}/input.csv
   ↓
Resultado:      /data/2026-04-29/input.csv

```

> **⚠️ Ojo:** Jinja solo funciona en parámetros designados como **"templated"** en la documentación de cada operador.

---

## 3. Variables en Airflow ⚙️

👀 **¿Qué son?**
Son un almacén de clave/valor guardado en la base de datos de Airflow.

Servir para guardar configuraciones que **no deben estar hardcodeadas** en el código Python (ej. rutas, credenciales de entorno, URLs).

```text
[ Interfaz UI / CLI / JSON ] ──> Guardas la Variable ──> La lees desde cualquier DAG

```

---

### 💻 ¿Cómo se consultan?

- **En código Python:**

```python
from airflow.sdk import Variable

# Lee la variable 'region', si no existe usa 'us-eastern' por defecto
region = Variable.get("region", default_var="us-eastern")

```

- **En plantillas Jinja:** `{{ var.value.region }}`
- **Para JSONs completos:** Usas `Variable.get("mi_json", deserialize_json=True)` o en Jinja `{{ var.json.mi_json.campo }}`.

---

## 4. Depuración y Resolución de Problemas 🛠️

Cuando algo no sale bien en producción, estos son los problemas clásicos y sus soluciones rápidas:

---

### ❓ Problema 1: "Mi DAG no se ejecuta según la programación"

- **Causa:** No ha pasado el tiempo necesario desde la fecha de inicio (`start_date`), o el servidor no tiene suficiente RAM/CPU.
- **Solución:** Ajusta el intervalo, dale más recursos a la máquina o distribuye mejor tus horarios.

---

### ❓ Problema 2: "El DAG no aparece en la interfaz"

- **Causa:** El archivo `.py` está guardado fuera de la carpeta que Airflow escanea.
- **Solución:** Revisa la ruta ejecutando en terminal:

```bash
airflow info

```

_(Busca la línea `dags_folder`)._

---

### ❓ Problema 3: "Error de sintaxis en el código"

- **Solución en 3 pasos rápidos:**

1. Revisa el aviso de **Import Errors** directo en el encabezado de la UI web.
2. Ejecuta en tu consola:

```bash
airflow dags list-import-errors

```

3. Ejecuta directamente el script con el intérprete de Python:

```bash
python3 mi_dag.py

```

---

### ⚡ Tip pro: ¿Cambiaste algo y no se actualiza?

Airflow revisa cambios cada 5 minutos. Si no quieres esperar, fuerza la actualización con:

```bash
airflow dags reserialize

```

---

🧠 **En una frase:**

Supervisa tu pipeline con **callbacks/notifiers**, dinamiza tus tareas con **Jinja y Variables**, y si algo falla, usa **`airflow info` o `python3**` para cazar el error al instante.
