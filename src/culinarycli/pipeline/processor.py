"""Класс CookingPipeline для последовательной обработки ингредиентов."""

from typing import Iterable, Iterator, List
import logging

from culinarycli.factories.transformers import IngredientList, IngredientOperation

logger = logging.getLogger("culinarycli")


class CookingPipeline:
    """Выполняет список операций над ингредиентами по порядку."""

    def __init__(self, operations: Iterable[IngredientOperation]) -> None:
        self._operations: List[IngredientOperation] = list(operations)

    def process(
        self, ingredients: IngredientList, verbose: bool = True
    ) -> IngredientList:
        """Последовательно применяет операции и возвращает результат."""
        result = ingredients
        for operation in self._operations:
            result = operation(result)
            logger.debug("Операция %s выполнена; результат: %s", operation.__name__, result)
        return result

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterator[IngredientOperation]:
        return iter(self._operations)
