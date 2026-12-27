"""CLI, файловый ввод-вывод и обработка ошибок Culinary CLI."""

import argparse
from pathlib import Path
from typing import List, Optional, Sequence
import sys
import logging

from culinarycli.logger import setup_logging

from culinarycli import __version__
from culinarycli.analyzers import Recipe
from culinarycli.factories import (
    create_heater,
    create_marinator,
    create_slicer,
)
from culinarycli.pipeline import CookingPipeline


def write_log(level: str, message: str, log_path: Path) -> None:
    """Записывает сообщение через настроенный модуль logging."""
    logger = logging.getLogger("culinarycli")
    logger.log(getattr(logging, level.upper(), logging.INFO), message)


def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Обработка ингредиентов рецепта.",
        epilog=(
            "Пример: python main.py -i data/input.txt --mode process "
            "--thickness 5 --sauce soy_sauce --temperature 180 -v"
        ),
    )
    parser.add_argument("-i", "--input", required=True, help="Путь к входному TXT-файлу.")
    parser.add_argument(
        "-o", "--output", default="data/output.txt",
        help="Путь к выходному TXT-файлу (по умолчанию: data/output.txt).",
    )
    parser.add_argument(
        "-m", "--mode", choices=("process", "analyze", "stats"),
        default="process", help="Режим: process, analyze или stats.",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Показывать подробные шаги обработки.")
    parser.add_argument("--thickness", type=int, default=None, help="Толщина нарезки в миллиметрах.")
    parser.add_argument("--sauce", type=str, default=None, help="Название соуса для маринования.")
    parser.add_argument("--temperature", type=int, default=None, help="Температура нагрева в градусах Цельсия.")
    return parser


def selected_operations(args: argparse.Namespace):
    """Создаёт операции только для переданных пользователем параметров."""
    operations = []
    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))
    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))
    if args.temperature is not None:
        operations.append(create_heater(args.temperature))
    return operations


def load_data(input_path: Path, log_path: Path) -> tuple[Optional[List[str]], int]:
    """Загружает ингредиенты из TXT; возвращает данные и код ошибки."""
    if not input_path.exists():
        message = f"Входной файл не найден: {input_path}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return None, 1
    if not input_path.is_file():
        message = f"Указанный путь не является файлом: {input_path}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return None, 1
    try:
        content = input_path.read_text(encoding="utf-8")
    except PermissionError:
        message = f"Нет прав на чтение файла: {input_path}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return None, 1
    except (OSError, UnicodeError) as error:
        message = f"Не удалось прочитать файл {input_path}: {error}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return None, 3 if isinstance(error, UnicodeError) else 1

    ingredients = [line.strip() for line in content.splitlines() if line.strip()]
    if not content.strip():
        message = f"Входной файл пуст: {input_path}. Продолжаю с пустым списком."
        logging.getLogger("culinarycli").warning(message)
        write_log("WARNING", message, log_path)
    else:
        write_log(
            "INFO",
            f"Загружен файл: {input_path} ({len(content)} символов, {len(ingredients)} ингредиентов)",
            log_path,
        )
    return ingredients, 0


def save_data(ingredients: List[str], output_path: Path, log_path: Path) -> int:
    """Сохраняет ингредиенты, создавая при необходимости родительские папки."""
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            "".join(f"{item}\n" for item in ingredients),
            encoding="utf-8",
        )
    except PermissionError:
        message = f"Нет прав на запись в файл: {output_path}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return 2
    except OSError as error:
        message = f"Ошибка записи файла {output_path}: {error}"
        logging.getLogger("culinarycli").error(message)
        write_log("ERROR", message, log_path)
        return 2
    write_log("INFO", f"Результат сохранён: {output_path} ({len(ingredients)} ингредиентов)", log_path)
    return 0


def mode_process(data: List[str], args: argparse.Namespace, log_path: Path) -> List[str]:
    """Собирает конвейер из фабрик и обрабатывает список ингредиентов."""
    operations = selected_operations(args)
    if not operations:
        message = "Фильтры не заданы — возвращаю исходные данные."
        logging.getLogger("culinarycli").warning(message)
        write_log("WARNING", message, log_path)
        return data
    pipeline = CookingPipeline(operations)
    result = pipeline.process(data, verbose=args.verbose)
    for operation in pipeline:
        write_log("INFO", f"Применена операция: {operation.__name__}; ингредиентов после операции: {len(result)}", log_path)
    return result


def mode_analyze(data: List[str], args: argparse.Namespace, log_path: Path) -> List[str]:
    """Применяет операции через Recipe и показывает историю и размер."""
    operations = selected_operations(args)
    if not operations:
        message = "Фильтры не заданы — возвращаю исходные данные."
        logging.getLogger("culinarycli").warning(message)
        write_log("WARNING", message, log_path)
        return data
    recipe = Recipe(data)
    for operation in operations:
        recipe(operation)
        write_log("INFO", f"Анализатор применил {operation.__name__}; размер: {len(recipe)}", log_path)
        if args.verbose:
            logging.getLogger("culinarycli").debug("Операция: %s; текущие ингредиенты: %s", operation.__name__, recipe.ingredients)
    logger = logging.getLogger("culinarycli")
    logger.info("%s", recipe)
    logger.info("Количество ингредиентов: %s", len(recipe))
    logger.info("История операций: %s", recipe.history())
    return recipe.ingredients


def mode_stats(data: List[str]) -> None:
    """Выводит четыре показателя по списку ингредиентов."""
    recipe = Recipe(data)
    unique_count = len(set(recipe.ingredients))
    duplicates = len(recipe) - unique_count
    unique_share = (unique_count / len(recipe) * 100) if len(recipe) else 0.0
    logger = logging.getLogger("culinarycli")
    logger.info("Статистика ингредиентов:")
    logger.info("Всего ингредиентов: %s", len(recipe))
    logger.info("Уникальных ингредиентов: %s", unique_count)
    logger.info("Повторяющихся записей: %s", duplicates)
    logger.info("Доля уникальных: %.1f%%", unique_share)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Разбирает аргументы, запускает выбранный режим и возвращает код выхода."""
    args = build_parser().parse_args(argv)
    project_root = Path(__file__).resolve().parents[2]
    log_path = project_root / "data" / "app.log"
    setup_logging(log_path, verbose=args.verbose)
    write_log("INFO", f"Запуск Culinary CLI версии {__version__}", log_path)
    write_log("INFO", f"Аргументы CLI: {vars(args)}", log_path)

    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = Path.cwd() / input_path
    data, exit_code = load_data(input_path, log_path)
    if exit_code != 0 or data is None:
        return exit_code

    if args.mode == "stats":
        mode_stats(data)
        write_log("INFO", "Статистика рассчитана", log_path)
        write_log("INFO", "Режим stats завершён", log_path)
        write_log("INFO", "Работа программы завершена", log_path)
        return 0

    if args.mode == "process":
        result = mode_process(data, args, log_path)
    else:
        result = mode_analyze(data, args, log_path)

    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path
    exit_code = save_data(result, output_path, log_path)
    if exit_code == 0:
        write_log("INFO", f"Работа программы завершена успешно в режиме {args.mode}", log_path)
    return exit_code
