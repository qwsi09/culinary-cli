"""Тесты декораторов ЛР № 8."""

import unittest
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from culinarycli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def add_ingredient(name):
            return f"Добавлен ингредиент: {name}"

        add_ingredient("Сыр")
        add_ingredient("Лук")
        self.assertEqual(add_ingredient.call_count, 2)

    def test_retry_success_after_failure(self):
        calls = {"count": 0}

        @retry(times=3)
        def unstable():
            calls["count"] += 1
            if calls["count"] < 2:
                raise ValueError("temporary")
            return "Готово!"

        self.assertEqual(unstable(), "Готово!")
        self.assertEqual(calls["count"], 2)

    def test_retry_reraises_last_error(self):
        @retry(times=2)
        def failing():
            raise ValueError("ошибка")

        with self.assertRaises(ValueError):
            failing()


if __name__ == "__main__":
    unittest.main()
