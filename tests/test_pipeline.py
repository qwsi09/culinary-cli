"""Тесты класса CookingPipeline."""

import unittest
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from culinarycli.factories import create_heater, create_slicer
from culinarycli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    def test_process(self):
        pipeline = CookingPipeline([create_slicer(5), create_heater(180)])
        self.assertEqual(
            pipeline.process(["chicken"]),
            ["chicken_sliced_5mm_heated_180C"],
        )

    def test_len_and_iter(self):
        pipeline = CookingPipeline([create_slicer(3), create_heater(200)])
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(
            [operation.__name__ for operation in pipeline],
            ["slicer", "heater"],
        )

    def test_empty_pipeline(self):
        pipeline = CookingPipeline([])
        self.assertEqual(pipeline.process(["carrot"]), ["carrot"])


if __name__ == "__main__":
    unittest.main()
