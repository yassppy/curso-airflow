# Airflow: Trigger Rules, Ramificación, HITL y Flujos de Producción

---

## 1. Trigger Rules y Tolerancia a Fallos ⚡

👀 **¿Qué es una Trigger Rule?**
Por defecto, una tarea solo se ejecuta si la anterior sale BIEN. Una **Trigger Rule** te permite **cambiar esta regla** para que una tarea se ejecute aunque la previa falle, se omita o tarde.

```text
Tarea A (Falla) ──> [ trigger_rule="all_failed" ] ──> Tarea B (¡Se ejecuta igual!)

```

---

### 💡 Reglas principales de desencadenado

| Regla                                | ¿Cuándo se ejecuta la tarea?                                   | Útil para...                         |
| ------------------------------------ | -------------------------------------------------------------- | ------------------------------------ |
| **`all_success`** _(predeterminada)_ | Todas las tareas previas tuvieron éxito.                       | El flujo normal de trabajo.          |
| **`all_failed`**                     | **Todas** las tareas previas fallaron.                         | Tareas de alerta o pánico.           |
| **`all_done`**                       | Todas las tareas terminaron _(sin importar si fallaron o no)_. | Tareas de limpieza (cleanup).        |
| **`one_failed`**                     | Al menos **una** tarea previa falló.                           | Notificar inmediatamente.            |
| **`one_success`**                    | Al menos **una** tarea previa tuvo éxito.                      | Continuar si al menos algo funcionó. |
| **`none_failed`**                    | Ninguna falló _(permite tareas omitidas)_.                     | Flujos con caminos condicionales.    |

---

### 🛡️ Tolerancia a fallos: `retries` y `retry_delay`

Si una tarea falla por un microcorte de red o porque un archivo no ha llegado, no la des por muerta:

```python
@task(
    retries=3,                         # Intenta hasta 3 veces más
    retry_delay=timedelta(minutes=5)   # Espera 5 min entre cada intento
)

```

---

### 🔗 TriggerDagRunOperator (Llamar a otro DAG)

Permite que un DAG "Padre" dispare un DAG "Hijo".

- `trigger_dag_id`: El ID del DAG que quieres encender.
- `wait_for_completion=True`: El DAG padre se pausa hasta que el hijo termine.
- `conf`: Le pasa un diccionario con datos al DAG hijo.

---

## 2. Ramificación (Branching) 🔀

👀 **¿Qué es la Ramificación?**
Es meterle un **"If / Else"** a tu pipeline. En lugar de ejecutar todas las tareas en línea recta, Airflow decide qué camino tomar y **omite (skips)** el otro.

---

### ✂️ El decorador `@task.branch`

Escribes una función de Python que evalúa una condición y **devuelve el `task_id**` de la tarea que debe ejecutarse a continuación.

```text
                ┌──> end_of_quarter_task (Mes 3, 6, 9, 12)
branch_task ────┤
                └──> regular_monthly_task (Resto de meses)

```

> **⚠️ Ojo:** Debes marcar **todas** las dependencias con la sintaxis de bitshift (`>>`). Si no vinculas las tareas omitidas, Airflow las ejecutará por error.

---

## 3. Operadores HITL (Human-In-The-Loop) 👤

👀 **¿Qué es HITL?**
Es poner un **freno de mano** en el pipeline para que una persona entre a la interfaz web de Airflow y **haga clic en "Aprobar" o "Rechazar"** antes de continuar.

---

### 🛑 Tipos de Operadores HITL

- **`HITLOperator`**: Clase base. Deja la tarea en estado aplazado _( deferred )_ para no gastar recursos del servidor mientras la persona responde.
- **`ApprovalOperator`**: El más común. Muestra un botón simple de **Aprobar / Rechazar**.
- **`HITLBranchOperator`**: Ramifica el flujo según lo que decida el usuario.
- **`HITLEntryOperator`**: Permite al usuario escribir datos en un formulario antes de seguir.

---

### 📝 Ejemplo de `ApprovalOperator`

```python
ApprovalOperator(
    task_id="aprobar_importacion",
    subject="Importación de datos - Requiere Aprobación",
    body="¿Revisaste que los montos cuadren en la BD?",
    execution_timeout=timedelta(hours=2), # Tiempo límite
    defaults="rejected",                   # Si expira el tiempo, rechaza
    assigned_users=["admin", "analista"]   # Quiénes pueden dar el click
)

```

---

## 4. Trucos de Producción y Pruebas 🚀

👀 **¿Cómo pruebas tareas desde la consola sin esperar al Scheduler?**

### 💻 Comandos CLI indispensables

- **Probar una sola tarea:**

```bash
airflow tasks test dag_id task_id 2026-08-27

```

- **Disparar un DAG completo manualmente:**

```bash
airflow dags trigger --logical-date 2026-08-27 dag_id

```

---

### 🔍 ¿Cómo saber qué campos aceptan Jinja `{{ }}`?

No todos los parámetros de un operador aceptan plantillas. Si dudas, abre la consola de Python y ejecuta:

```python
import python3
>>> from airflow.providers.standard.operators.bash import BashOperator
>>> help(BashOperator)

```

> Busca la línea que dice **`template_fields`**. Ahí te dirá exactamente qué variables aceptan Jinja (ej. `bash_command`, `env`).

---

🧠 **En una frase:**

Usa **`TriggerRules`** para gestionar fallos, **`@task.branch`** para bifurcar tu flujo, **`ApprovalOperator`** cuando necesites aprobación humana y la consola de comandos para probar todo **antes** de enviarlo a producción.
