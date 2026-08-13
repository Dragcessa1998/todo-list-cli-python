"""Tests for the todo list CLI."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import app


class TodoListTests(unittest.TestCase):
    def setUp(self):
        app.todos.clear()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_file = app.TODOS_FILE
        app.TODOS_FILE = Path(self.temp_dir.name) / "todos.csv"

    def tearDown(self):
        app.todos.clear()
        app.TODOS_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_add_many_tasks_and_print_numbered_list(self):
        self.assertEqual(app.add_one_task("  Call warehouse  "), "Call warehouse")
        app.add_one_task("Confirm delivery")

        output = io.StringIO()
        with redirect_stdout(output):
            rendered = app.print_list()

        self.assertEqual(app.todos, ["Call warehouse", "Confirm delivery"])
        self.assertEqual(rendered, "1. Call warehouse\n2. Confirm delivery")
        self.assertIn(rendered, output.getvalue())

    def test_empty_titles_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            app.add_one_task("   ")

    def test_delete_task_uses_one_based_position(self):
        app.todos.extend(["First", "Second", "Third"])

        self.assertEqual(app.delete_task("2"), "Second")
        self.assertEqual(app.todos, ["First", "Third"])

        with self.assertRaisesRegex(ValueError, "out of range"):
            app.delete_task(3)

    def test_save_and_load_csv_preserves_titles(self):
        app.todos.extend(["Call Madrid, then Lisbon", "Prepare route notes"])

        self.assertEqual(app.save_todos(), 2)
        app.todos.clear()
        loaded = app.load_todos()

        self.assertEqual(loaded, ["Call Madrid, then Lisbon", "Prepare route notes"])

    def test_missing_csv_loads_an_empty_list(self):
        app.todos.append("Temporary")
        self.assertEqual(app.load_todos(), [])

    def test_complete_cli_flow(self):
        answers = iter([
            "1", "Book courier",
            "1", "Email manifest",
            "2",
            "4",
            "3", "1",
            "5",
            "6",
        ])
        output = io.StringIO()

        with patch("builtins.input", side_effect=lambda _prompt="": next(answers)):
            with redirect_stdout(output):
                app.run_cli()

        self.assertEqual(app.todos, ["Book courier", "Email manifest"])
        transcript = output.getvalue()
        self.assertIn("1. Book courier", transcript)
        self.assertIn("Deleted: Book courier", transcript)
        self.assertIn("Loaded 2 task(s)", transcript)
        self.assertIn("Goodbye!", transcript)


if __name__ == "__main__":
    unittest.main()
