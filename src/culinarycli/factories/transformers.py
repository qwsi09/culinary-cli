"""Фабрики операций обработки ингредиентов."""

from collections.abc import Callable, Iterable
from typing import List


IngredientList = List[str]
IngredientOperation = Callable[[IngredientList], IngredientList]


def create_slicer(thickness: int) -> IngredientOperation:
    """Создаёт функцию, добавляющую ингредиентам толщину нарезки."""

    def slicer(ingredients: IngredientList) -> IngredientList:
        return [item + f"_sliced_{thickness}mm" for item in ingredients]

    return slicer


def create_marinator(sauce: str) -> IngredientOperation:
    """Создаёт функцию, добавляющую ингредиентам название соуса."""

    def marinator(ingredients: IngredientList) -> IngredientList:
        return [item + f"_in_{sauce}" for item in ingredients]

    return marinator


def create_heater(temperature: int) -> IngredientOperation:
    """Создаёт функцию, добавляющую ингредиентам температуру нагрева."""

    def heater(ingredients: IngredientList) -> IngredientList:
        return [item + f"_heated_{temperature}C" for item in ingredients]

    return heater


def create_pipeline(
    operations: Iterable[IngredientOperation],
) -> IngredientOperation:
    """Создаёт функцию-конвейер из последовательности операций."""

    def pipeline(ingredients: IngredientList) -> IngredientList:
        result = ingredients
        for operation in operations:
            result = operation(result)
        return result

    return pipeline
