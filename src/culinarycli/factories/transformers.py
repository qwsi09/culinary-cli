"""Фабрики операций обработки ингредиентов. главная папка"""

#импорт бибилтотеки
from collections.abc import Callable, Iterable   
from typing import List    


IngredientList = List[str]   #создаем переменную со списком
IngredientOperation = Callable[[IngredientList], IngredientList]    #переменная,которая принимает список ингредиентов и возвращает список ингредиентов»


def create_slicer(thickness: int) -> IngredientOperation:    #создание нарезки
    """Создаёт функцию, добавляющую ингредиентам толщину нарезки."""

    def slicer(ingredients: IngredientList) -> IngredientList:   #принимает список ингредиентов. как бы выполняет нарезку.
        return [item + f"_sliced_{thickness}mm" for item in ingredients]   #возврат генератор списка - перебирает каждый ингредиент, добавляет к нему информацию о нарезке и помещает результат в новый список.

    return slicer    #возврат самой ф


def create_marinator(sauce: str) -> IngredientOperation:   #создание маринования
    """Создаёт функцию, добавляющую ингредиентам название соуса."""
 
    def marinator(ingredients: IngredientList) -> IngredientList:   #Передаём название соуса/ получает список ингредиентов и возвращает обработанный список
        return [item + f"_in_{sauce}" for item in ingredients]    #возврат нового списка с добавленным соусом, методом перебора

    return marinator   #возврат самой ф


def create_heater(temperature: int) -> IngredientOperation:    #создание нагрева
    """Создаёт функцию, добавляющую ингредиентам температуру нагрева."""

    def heater(ingredients: IngredientList) -> IngredientList:     #принимает список ингредиентов
        return [item + f"_heated_{temperature}C" for item in ingredients]    #вовзрат нового 

    return heater    #возврат самой ф


def create_pipeline(    #создание конвейера. объединяет несколько операций обработки ингредиентов в одну последовательность
    operations: Iterable[IngredientOperation],
) -> IngredientOperation:
    """Создаёт функцию-конвейер из последовательности операций."""

    def pipeline(ingredients: IngredientList) -> IngredientList:    #получает список ингредиентов и должна последовательно обработать его всеми операциями.
        result = ingredients    #создаем переменную. в неё записываем исходный список ингредиентов
        for operation in operations:    #перебирает все операции из списка operations и записываем в переменную
            result = operation(result)   
        return result    #вовзрат результата

    return pipeline    #вовзрат самой ф
