"""Lista de tareas CLI para el equipo de operaciones.

Permite agregar, listar, eliminar, guardar y cargar tareas desde la terminal.
Las tareas se guardan en todos.csv, una tarea por fila.
"""

import csv
import os

TODOS_FILE = "todos.csv"

todos = []


def add_one_task(title):
    """Agrega una tarea nueva al final de la lista en memoria.

    Devuelve True si se agregó y False si el título estaba vacío.
    """
    clean_title = title.strip()
    if not clean_title:
        return False
    todos.append(clean_title)
    return True


def print_list():
    """Muestra todas las tareas con su posición numérica (empezando en 1)."""
    if not todos:
        print("No hay tareas pendientes.")
        return
    print("Tareas pendientes:")
    for position, title in enumerate(todos, start=1):
        print(f"  {position}. {title}")


def delete_task(number_to_delete):
    """Elimina la tarea que ocupa la posición indicada (empezando en 1).

    Devuelve el título eliminado, o None si la posición no existe.
    """
    if not isinstance(number_to_delete, int) or isinstance(number_to_delete, bool):
        return None
    if number_to_delete < 1 or number_to_delete > len(todos):
        return None
    return todos.pop(number_to_delete - 1)


def save_todos():
    """Guarda la lista actual en todos.csv (sobrescribe el archivo)."""
    with open(TODOS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for title in todos:
            writer.writerow([title])
    return len(todos)


def load_todos():
    """Carga las tareas de todos.csv y reemplaza la lista en memoria.

    Si el archivo no existe, la lista queda vacía. Devuelve cuántas tareas cargó.
    """
    todos.clear()
    if not os.path.exists(TODOS_FILE):
        return 0
    with open(TODOS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0].strip():
                todos.append(row[0].strip())
    return len(todos)


MENU = """
=============================
   LISTA DE TAREAS - CLI
=============================
  1. Agregar tarea
  2. Ver tareas
  3. Eliminar tarea
  4. Guardar tareas en todos.csv
  5. Cargar tareas de todos.csv
  6. Salir
"""


def ask_new_tasks():
    """Pide tareas una tras otra hasta que el usuario deja la línea vacía."""
    print("Escribe una tarea por línea. Deja la línea vacía y pulsa Enter para terminar.")
    added = 0
    while True:
        title = input("Nueva tarea: ")
        if not title.strip():
            break
        add_one_task(title)
        added += 1
    print(f"Se agregaron {added} tarea(s).")


def ask_delete_task():
    """Muestra la lista y pide el número de la tarea a eliminar."""
    if not todos:
        print("No hay tareas para eliminar.")
        return
    print_list()
    answer = input("Número de la tarea a eliminar: ").strip()
    if not answer.isdigit():
        print("Escribe un número de la lista.")
        return
    removed = delete_task(int(answer))
    if removed is None:
        print(f"No existe la tarea {answer}. Elige un número entre 1 y {len(todos)}.")
    else:
        print(f"Tarea eliminada: {removed}")


def main():
    """Bucle principal del menú."""
    try:
        run_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nSaliendo. Recuerda guardar con la opción 4 antes de cerrar.")


def run_menu():
    """Muestra el menú y ejecuta la opción elegida hasta que el usuario sale."""
    count = load_todos()
    print(f"Se cargaron {count} tarea(s) de {TODOS_FILE}.")
    while True:
        print(MENU)
        option = input("Elige una opción (1-6): ").strip()
        if option == "1":
            ask_new_tasks()
        elif option == "2":
            print_list()
        elif option == "3":
            ask_delete_task()
        elif option == "4":
            saved = save_todos()
            print(f"Se guardaron {saved} tarea(s) en {TODOS_FILE}.")
        elif option == "5":
            loaded = load_todos()
            print(f"Se cargaron {loaded} tarea(s) de {TODOS_FILE}.")
        elif option == "6":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida. Elige un número del 1 al 6.")


if __name__ == "__main__":
    main()
