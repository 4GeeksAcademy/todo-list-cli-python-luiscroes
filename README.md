# Lista de tareas CLI en Python

Herramienta de terminal para que el equipo de operaciones de una empresa de logística apunte y gestione sus tareas pendientes sin perderlas entre turnos. Permite agregar tareas, verlas numeradas, eliminarlas por su número y guardarlas en `todos.csv` para recuperarlas en la siguiente sesión.

Usa solo la librería estándar de Python (`csv`, `os`, `unittest`).

## Cómo ejecutarlo

```bash
python3 app.py      # abre el menú de la lista de tareas
python3 test.py     # ejecuta las pruebas
```

`python3 main.py` (el punto de entrada de la plantilla) también abre el menú.

Al arrancar, la aplicación carga automáticamente las tareas guardadas en `todos.csv` si el archivo existe.

## Menú

```
=============================
   LISTA DE TAREAS - CLI
=============================
  1. Agregar tarea
  2. Ver tareas
  3. Eliminar tarea
  4. Guardar tareas en todos.csv
  5. Cargar tareas de todos.csv
  6. Salir
```

- **1. Agregar tarea:** pide tareas una por línea; se pueden añadir tantas como hagan falta. Una línea vacía vuelve al menú.
- **2. Ver tareas:** muestra la lista numerada (1, 2, 3…). Ese número es el que se usa para eliminar.
- **3. Eliminar tarea:** muestra la lista y pide el número de la tarea a eliminar.
- **4. Guardar:** escribe la lista actual en `todos.csv` (una tarea por fila).
- **5. Cargar:** reemplaza la lista en memoria por el contenido de `todos.csv`.
- **6. Salir.** Con `Ctrl + C` también se sale sin errores.

Editar una tarea queda fuera de esta versión: se elimina y se vuelve a crear.

## Ejemplo de sesión

```
Elige una opción (1-6): 1
Escribe una tarea por línea. Deja la línea vacía y pulsa Enter para terminar.
Nueva tarea: Revisar entregas
Nueva tarea: Llamar a SEUR por la incidencia 4821
Nueva tarea: Inventario pasillo 3, zona B
Nueva tarea:
Se agregaron 3 tarea(s).

Elige una opción (1-6): 3
Tareas pendientes:
  1. Revisar entregas
  2. Llamar a SEUR por la incidencia 4821
  3. Inventario pasillo 3, zona B
Número de la tarea a eliminar: 2
Tarea eliminada: Llamar a SEUR por la incidencia 4821

Elige una opción (1-6): 4
Se guardaron 2 tarea(s) en todos.csv.
```

## Funciones

| Función | Qué hace |
|---|---|
| `add_one_task(title)` | Agrega una tarea al final de la lista. Ignora títulos vacíos y quita espacios sobrantes. |
| `print_list()` | Muestra las tareas numeradas desde 1, o un aviso si no hay ninguna. |
| `delete_task(number_to_delete)` | Elimina la tarea de esa posición (desde 1) y devuelve su título. Si el número no existe, devuelve `None` y la lista no cambia. |
| `save_todos()` | Guarda las tareas en `todos.csv` con el módulo `csv`, así los títulos con comas o comillas se conservan intactos. |
| `load_todos()` | Lee `todos.csv` y reconstruye la lista. Si el archivo no existe, la lista queda vacía en lugar de fallar. |

## Pruebas

`test.py` usa `unittest` y trabaja en una carpeta temporal para no tocar el `todos.csv` real. Comprueba:

- agregar tareas en orden, ignorar títulos vacíos y agregar muchas en la misma ejecución;
- la numeración de `print_list()` y el aviso de lista vacía;
- eliminar la posición correcta y rechazar posiciones inválidas (0, fuera de rango, negativas, texto);
- guardar y cargar de ida y vuelta, incluidos títulos con comas y comillas;
- que cargar reemplaza la lista en memoria y que funciona sin archivo.
