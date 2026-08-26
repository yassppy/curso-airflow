# Operadores y programación en Airflow

## ⚙️ Operadores

Los **Operators** representan una **tarea individual** dentro de un DAG.

- `@task` → define una tarea mediante una función de Python.
- `@task.bash` → ejecuta comandos o scripts **Bash**.

### 🔗 Orden de tareas

El operador `>>` permite definir **dependencias y orden de ejecución**:

```python
tarea_1 >> tarea_2 >> tarea_3
```

> **Primero se ejecuta `tarea_1`, luego `tarea_2` y finalmente `tarea_3`.**

---

## ⏰ DAG Runs

Una **DAG Run** es una **ejecución concreta de un DAG**.

Puede iniciarse:

- ▶️ **Manualmente**
- 🕐 **Automáticamente mediante `schedule`**

Cada ejecución mantiene el estado del DAG y de sus tareas.

**Estados principales:**

```text
running → en ejecución
success → terminó correctamente
failed  → terminó con error
```

Las tareas también pueden estar en `queued` o `skipped`.

---

## 📅 Programar un DAG

El parámetro **`schedule`** indica **con qué frecuencia puede ejecutarse** un DAG.

También puedes definir:

- `start_date` → desde cuándo puede comenzar a programarse.
- `end_date` → hasta cuándo puede programarse.
- `schedule` → cada cuánto se programa.

### 🕐 Formas de programar

**Cron:**

```text
0 * * * *
```

→ Cada hora.

**Presets:**

```text
@hourly      → cada hora
@daily       → cada día
@weekly      → cada semana
@once        → una sola vez
@continuous  → vuelve a ejecutar al terminar la anterior
None         → no se programa automáticamente
```

También puedes usar **intervalos de tiempo** como minutos, horas, días o semanas.

### ⚠️ Importante

Airflow **no ejecuta el DAG inmediatamente al llegar al `start_date`**. Primero debe cumplirse el intervalo definido.

Por ejemplo:

```text
start_date = 25 de febrero
schedule   = @daily

Primera ejecución → 26 de febrero
```

### Resumen

> **Operator = tarea. DAG Run = una ejecución del DAG. `schedule` = cuándo se programa. `>>` = en qué orden se ejecutan las tareas.**

Tienes razón. Para estudio faltó el por qué, cuándo usarlo/no usarlo y la sintaxis correcta de TaskFlow (`resultado = tarea()`). Quedaría así:

## 🔄 ¿Qué es XCom?

XCom (Cross Communication) permite pasar datos entre tareas dentro de un mismo DAG.

> Se usa cuando una tarea necesita el resultado de otra.

### ✅ ¿Cuándo usar XCom?

Úsalo para compartir datos pequeños, por ejemplo:

- 📄 Nombre de un archivo.

- 🔗 URL o URI.

- 🔢 Cantidad de registros.

- 📦 Diccionarios o valores simples.

### ❌ ¿Cuándo NO usar XCom?

No envíes datos pesados porque XCom se guarda en la base de datos de metadatos.

- DataFrames grandes.

- Archivos o imágenes.

- Bases de datos completas.

> Mejor práctica: guarda los datos grandes en S3, una base de datos o un archivo y pasa solo la referencia (ruta o URI) con XCom.

## 🐍 Sintaxis con `@task`

La salida de una tarea se guarda en una variable y se pasa a la siguiente.

Python

Ejecutar

```
datos = get_data()
clean_data(datos)
```

Esto hace dos cosas automáticamente:

1. 📤 Pasa el resultado de `get_data()` a `clean_data()`.

2. 🔗 Crea la dependencia entre ambas tareas (primero `get_data`, luego `clean_data`).

### 🧠 En una frase

> XCom = compartir resultados pequeños entre tareas y crear dependencias automáticamente.

## 👀 ¿Qué es un Sensor?

Un **Sensor** es un tipo de **Operator** que espera hasta que se cumpla una condición.

Por ejemplo:

```text
Esperar archivo
      ↓
Procesar datos
      ↓
Generar reporte
```

> **Sensor = esperar hasta que algo ocurra para continuar.**

### ✅ ¿Cuándo usarlo?

Úsalo cuando **no sabes exactamente cuándo se cumplirá una condición**.

- 📄 Esperar a que aparezca un archivo.
- 🗄️ Esperar nuevos datos en una BD.
- 🌐 Esperar una respuesta de una API.
- 🔗 Esperar a que termine una tarea de otro DAG.

---

## ⚙️ Configuración importante

| Parámetro       | ¿Qué hace?                          |
| --------------- | ----------------------------------- |
| `mode`          | Define cómo espera el sensor.       |
| `poke_interval` | Cada cuánto comprueba la condición. |
| `timeout`       | Tiempo máximo que puede esperar.    |

### `mode`

- **`poke`** → sigue comprobando y mantiene ocupado un worker.
- **`reschedule`** → libera el worker mientras espera.

> **`reschedule` es útil cuando la espera puede ser larga.**

---

## 📄 Ejemplo: `FileSensor`

`FileSensor` espera hasta que **exista un archivo**.

```python
file_sensor = FileSensor(
    task_id="esperar_archivo",
    filepath="salesdata.csv",
    poke_interval=300,
    timeout=3000
)
```

En este caso:

- Busca `salesdata.csv`.
- Comprueba cada **5 minutos**.
- Si no aparece dentro del tiempo límite → **falla**.

### 🧩 Otros sensores

- **`ExternalTaskSensor`** → espera una tarea de otro DAG.
- **`HttpSensor`** → espera una respuesta concreta de una URL.
- **`SqlSensor`** → espera que una consulta SQL cumpla una condición.

### 🧠 En una frase

> **Sensor = una tarea que espera una condición antes de permitir que el flujo continúe.**
