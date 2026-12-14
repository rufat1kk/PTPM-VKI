import os
import unittest
from unittest.mock import Mock, patch

from calculator import TriangleCalculator
from database import TriangleDatabase
from notifier import Notifier
from controller import TriangleController
from user_io import UserIO


# --- Заглушка UserIO для тестов ---
class StubUserIO(UserIO):
    def __init__(self, sides):
        self.sides = sides

    def get_sides(self):
        return self.sides


# --- Заглушка Notifier ---
class StubNotifier(Notifier):
    def __init__(self):
        self.sent = []

    def send(self, message):
        self.sent.append(message)
        return True


class TestIntegration(unittest.TestCase):
    """3 интеграционных теста: реальные Calculator + DB + Controller."""

    def setUp(self):
        self.db_path = "test_triangles.db"
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        self.db = TriangleDatabase(self.db_path)
        self.calc = TriangleCalculator()

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_controller_adds_new_record_and_returns_result(self):
        """Интеграция: пустая БД -> вычисление -> запись в БД -> результат."""
        ui = StubUserIO((3, 3, 3))
        notifier = StubNotifier()
        controller = TriangleController(self.calc, self.db, ui, notifier)

        result = controller.process()

        self.assertEqual(result, "Треугольник равносторонний")
        self.assertEqual(self.db.get(3, 3, 3), ("равносторонний", None))
        self.assertEqual(notifier.sent, ["Треугольник равносторонний"])

    def test_controller_uses_cache_from_database(self):
        """Интеграция: если запись есть в БД, calculator не вызывается."""
        self.db.add(5, 5, 5, "равносторонний", None)

        ui = StubUserIO((5, 5, 5))
        notifier = StubNotifier()
        calc_mock = Mock(wraps=self.calc)
        controller = TriangleController(calc_mock, self.db, ui, notifier)

        result = controller.process()

        self.assertEqual(result, "Треугольник равносторонний")
        calc_mock.check_triangle.assert_not_called()

    def test_controller_saves_error_for_invalid_triangle(self):
        """Интеграция: невалидные данные -> ошибка в БД и в результате."""
        ui = StubUserIO((1, 1, 10))
        notifier = StubNotifier()
        controller = TriangleController(self.calc, self.db, ui, notifier)

        result = controller.process()

        self.assertTrue(result.startswith("Ошибка:"))
        stored = self.db.get(1, 1, 10)
        self.assertIsNotNone(stored)
        self.assertIsNone(stored[0])
        self.assertIn("не существует", stored[1])


class TestIsolationWithMocks(unittest.TestCase):
    """2 теста с изоляцией модулей через unittest.mock."""

    def test_user_io_is_mocked(self):
        """Изоляция: user_io подменяется Mock — ввод имитируется."""
        calc = TriangleCalculator()
        db = Mock()
        db.get.return_value = None
        notifier = Mock()

        ui = Mock()
        ui.get_sides.return_value = (6, 6, 10)

        controller = TriangleController(calc, db, ui, notifier)
        result = controller.process()

        self.assertEqual(result, "Треугольник равнобедренный")
        ui.get_sides.assert_called_once()
        db.add.assert_called_once_with(6, 6, 10, "равнобедренный", None)
        notifier.send.assert_called_once_with("Треугольник равнобедренный")

    @patch("builtins.input", side_effect=["3", "4", "5"])
    def test_console_input_patched(self, mock_input):
        """Изоляция: подмена input() для ConsoleUserIO."""
        from user_io import ConsoleUserIO
        ui = ConsoleUserIO()
        a, b, c = ui.get_sides()
        self.assertEqual((a, b, c), (3.0, 4.0, 5.0))
        self.assertEqual(mock_input.call_count, 3)


if __name__ == "__main__":
    unittest.main()