"""Пакет для обработки ингредиентов и рецептов."""

__version__ = "1.0.0"

from .analyzers import Recipe
from .pipeline import CookingPipeline

__all__ = ["Recipe", "CookingPipeline", "__version__"]
