"""Тесты класса Recipe."""

import unittest
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from culinarycli.analyzers import Recipe
from culinarycli.factories import create_slicer, create_marinator


class TestRecipe(unittest.TestCase):
    def test_call_and_history(self):
        recipe = Recipe(["chicken", "potato"])
        recipe(create_slicer(5))
        recipe(create_marinator("soy"))
        self.assertEqual(
            recipe.ingredients,
            ["chicken_sliced_5mm_in_soy", "potato_sliced_5mm_in_soy"],
        )
        self.assertEqual(recipe.history(), ["slicer", "marinator"])

    def test_len_and_str(self):
        recipe = Recipe(["a", "b", "c", "d"])
        self.assertEqual(len(recipe), 4)
        self.assertIn("['a', 'b', 'c']", str(recipe))

    def test_history_returns_operation_names(self):
        recipe = Recipe(["a"])
        recipe(create_slicer(2))
        self.assertEqual(recipe.history(), ["slicer"])


if __name__ == "__main__":
    unittest.main()
