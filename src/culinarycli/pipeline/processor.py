"""Класс CookingPipeline для последовательной обработки ингредиентов. конвейер позволяет объединить несколько операций и выполнить их одну за другой"""

from typing import Iterable, Iterator, List

from culinarycli.factories.transformers import IngredientList, IngredientOperation


class CookingPipeline:
    """Выполняет список операций над ингредиентами по порядку."""

    def __init__(self, operations: Iterable[IngredientOperation]) -> None:    #автоматически запускается при создании объекта класса
        self._operations: List[IngredientOperation] = list(operations)   #метод ничего не возвращает

    def process(   #выполняет операции над ингредиентами
        self, ingredients: IngredientList, verbose: bool = True
    ) -> IngredientList:
        """Последовательно применяет операции и возвращает результат."""
        result = ingredients    #создаем переменную
        for operation in self._operations:   #перебирает все операции, которые мы сохранили в self._operations
            result = operation(result)   #сохр в переменную
            if verbose:    #программа проверяет, нужно ли выводить информацию о выполнении операций
                print(f"Операция: {operation.__name__}")
                print(f"Результат: {result}")
        return result    #вовзврат рез работы метода

    def __len__(self) -> int:   #кол эл 
        return len(self._operations)    #возврат кол операций

    def __iter__(self) -> Iterator[IngredientOperation]:     #метод позволяет перебирать объект CookingPipeline с помощью цикла for
        return iter(self._operations)   #возврат 
