"""Профилирование Culinary CLI для лабораторной работы 11."""
import cProfile
import pstats
from io import StringIO
from argparse import Namespace
from pathlib import Path
import timeit
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from culinarycli.cli import mode_process, mode_analyze, mode_stats
from culinarycli.factories import create_slicer, create_marinator, create_heater
from culinarycli.pipeline import CookingPipeline

DATA = [f"ingredient_{i}" for i in range(1000)]
ARGS = Namespace(thickness=2, sauce="soy", temperature=180, verbose=False)
LOG = ROOT / "data" / "profile.log"


def profile_function(label, function):
    profiler = cProfile.Profile()
    profiler.enable()
    function()
    profiler.disable()
    stream = StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
    stats.print_stats(5)
    print(f"\n=== cProfile: {label} (топ-5) ===")
    print(stream.getvalue())


if __name__ == "__main__":
    profile_function("process", lambda: mode_process(DATA, ARGS, LOG))
    profile_function("analyze", lambda: mode_analyze(DATA, ARGS, LOG))
    profile_function("stats", lambda: mode_stats(DATA))

    operations = [create_slicer(2), create_marinator("soy"), create_heater(180)]
    pipeline = CookingPipeline(operations)
    elapsed = timeit.timeit(lambda: pipeline.process(DATA, verbose=False), number=100)
    print(f"\ntimeit: 100 вызовов CookingPipeline.process на 1000 ингредиентах: {elapsed:.6f} сек")

    for label, func in [
        ("process", lambda: mode_process(DATA, ARGS, LOG)),
        ("analyze", lambda: mode_analyze(DATA, ARGS, LOG)),
        ("stats", lambda: mode_stats(DATA)),
    ]:
        elapsed = timeit.timeit(func, number=20)
        print(f"timeit: 20 запусков режима {label}: {elapsed:.6f} сек")
