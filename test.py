"""Pruebas de la lista de tareas CLI (solo librería estándar: unittest)."""

import contextlib
import io
import os
import tempfile
import unittest

import app


class TodoListTests(unittest.TestCase):
    def setUp(self):
        # Cada prueba trabaja en una carpeta temporal para no tocar el todos.csv real.
        self.original_dir = os.getcwd()
        self.temp_dir = tempfile.TemporaryDirectory()
        os.chdir(self.temp_dir.name)
        app.todos.clear()

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()
        app.todos.clear()

    def output_of(self, function):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            function()
        return buffer.getvalue()

    def test_add_one_task_appends_in_order(self):
        app.add_one_task("Revisar entregas del turno de mañana")
        app.add_one_task("Llamar al transportista")
        self.assertEqual(app.todos, ["Revisar entregas del turno de mañana", "Llamar al transportista"])

    def test_add_one_task_ignores_empty_titles(self):
        self.assertFalse(app.add_one_task("   "))
        self.assertEqual(app.todos, [])

    def test_add_many_tasks_in_same_run(self):
        for number in range(1, 21):
            app.add_one_task(f"Tarea {number}")
        self.assertEqual(len(app.todos), 20)

    def test_print_list_shows_numbered_positions(self):
        app.add_one_task("Primera")
        app.add_one_task("Segunda")
        output = self.output_of(app.print_list)
        self.assertIn("1. Primera", output)
        self.assertIn("2. Segunda", output)

    def test_print_list_with_no_tasks(self):
        self.assertIn("No hay tareas pendientes.", self.output_of(app.print_list))

    def test_delete_task_removes_correct_position(self):
        for title in ["A", "B", "C"]:
            app.add_one_task(title)
        self.assertEqual(app.delete_task(2), "B")
        self.assertEqual(app.todos, ["A", "C"])

    def test_delete_task_rejects_invalid_positions(self):
        app.add_one_task("Unica")
        for invalid in [0, 2, -1, "1", True]:
            self.assertIsNone(app.delete_task(invalid))
        self.assertEqual(app.todos, ["Unica"])

    def test_save_and_load_round_trip(self):
        tasks = ["Preparar ruta Zaragoza", "Revisar stock, pasillo 4", 'Confirmar "urgente"']
        for title in tasks:
            app.add_one_task(title)
        self.assertEqual(app.save_todos(), 3)
        app.todos.clear()
        self.assertEqual(app.load_todos(), 3)
        self.assertEqual(app.todos, tasks)

    def test_save_writes_one_task_per_row(self):
        app.add_one_task("Uno")
        app.add_one_task("Dos")
        app.save_todos()
        with open(app.TODOS_FILE, encoding="utf-8") as file:
            self.assertEqual(file.read().splitlines(), ["Uno", "Dos"])

    def test_load_replaces_current_list(self):
        app.add_one_task("Guardada")
        app.save_todos()
        app.add_one_task("Sin guardar")
        app.load_todos()
        self.assertEqual(app.todos, ["Guardada"])

    def test_load_without_file_leaves_empty_list(self):
        app.add_one_task("En memoria")
        self.assertEqual(app.load_todos(), 0)
        self.assertEqual(app.todos, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
