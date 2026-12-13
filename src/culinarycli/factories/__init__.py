"""Фабрики-замыкания для преобразования ингредиентов."""

from .transformers import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)

__all__ = [
    "create_slicer",
    "create_marinator",
    "create_heater",
    "create_pipeline",
]
