"""Класс Recipe для хранения ингредиентов и истории операций. класс хранит ингредиенты, применяет к ним операции и запоминает историю обработки."""

from typing import List

from culinarycli.factories.transformers import IngredientList, IngredientOperation


class Recipe:
    """Хранит ингредиенты, применяет операции и сохраняет историю."""

    def __init__(self, ingredients: IngredientList) -> None:   #автоматически запускается, когда мы создаём новый объект класса.
        self._ingredients: IngredientList = ingredients     #Сохраняем переданный список ингредиентов в объекте
        self._history: List[str] = []      #Создаём пустой список истории операций

    def __call__(self, operation: IngredientOperation) -> None:      #позволяет вызывать объект класса как обычную функцию
        self._ingredients = operation(self._ingredients)     #выполняет переданную операцию и сохраняет результат обратно в объекте
        self._history.append(operation.__name__)      #Добавляем название выполненной операции в историю

    def __len__(self) -> int:    #подсчёт ингредиентов и возврат кол ингредиентов с списке
        return len(self._ingredients)

    def __str__(self) -> str:     #красивое отображение объекта и возврат строку с ингредиентами
        return f"Ингредиенты: {self._ingredients[:3]}"

    def history(self) -> List[str]:    #получение истории операций и возврат 
        """Возвращает историю выполненных операций."""
        return self._history

    @property     #превращает метод в свойство
    def ingredients(self) -> IngredientList:
        """Возвращает текущий список ингредиентов."""
        return list(self._ingredients)
