"""Дымовые тесты фабрик преобразования."""

import unittest
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from culinarycli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)


class TestFactories(unittest.TestCase):
    def setUp(self):
        self.ingredients = ["chicken", "potato"]

    def test_slicer(self):
        self.assertEqual(create_slicer(5)(self.ingredients),
                         ["chicken_sliced_5mm", "potato_sliced_5mm"])

    def test_marinator(self):
        self.assertEqual(create_marinator("soy")(self.ingredients),
                         ["chicken_in_soy", "potato_in_soy"])

    def test_heater(self):
        self.assertEqual(create_heater(180)(self.ingredients),
                         ["chicken_heated_180C", "potato_heated_180C"])

    def test_empty_input(self):
        self.assertEqual(create_slicer(5)([]), [])

    def test_pipeline_factory(self):
        pipeline = create_pipeline([create_slicer(5), create_heater(180)])
        self.assertEqual(
            pipeline(["chicken"]),
            ["chicken_sliced_5mm_heated_180C"],
        )


if __name__ == "__main__":
    unittest.main()
