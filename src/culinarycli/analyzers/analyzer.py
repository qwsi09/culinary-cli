"""Класс Recipe для хранения ингредиентов и истории операций."""

from typing import List

from culinarycli.factories.transformers import IngredientList, IngredientOperation


class Recipe:
    """Хранит ингредиенты, применяет операции и сохраняет историю."""

    def __init__(self, ingredients: IngredientList) -> None:
        self._ingredients: IngredientList = ingredients
        self._history: List[str] = []

    def __call__(self, operation: IngredientOperation) -> None:
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        return f"Ингредиенты: {self._ingredients[:3]}"

    def history(self) -> List[str]:
        """Возвращает историю выполненных операций."""
        return self._history

    @property
    def ingredients(self) -> IngredientList:
        """Возвращает текущий список ингредиентов."""
        return list(self._ingredients)
