# Culinary CLI

Консольная утилита для обработки ингредиентов рецептов. Программа использует фабрики-замыкания, декораторы, класс `Recipe` и класс-конвейер `CookingPipeline`, перенесённые из лабораторной работы № 8.

## 1. Вариант и предметная область

Лабораторная работа № 10, вариант **Closure_3** (на основе ЛР № 8). Предметная область — ингредиенты и рецепты.

## 2. Формат входных данных

Используется `.txt`: каждый ингредиент является отдельной строкой, поэтому для плоского списка строк JSON не нужен.

Пример `data/input.txt`:

```text
chicken
potato
carrot
onion
```

## 3. Структура проекта

```text
culinary-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── main.py
├── data/
│   └── input.txt
├── src/
│   └── culinarycli/
│       ├── __init__.py
│       ├── cli.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    └── demo_usage.sh
```

## 4. Установка и требования

Требуется Python 3.9 или новее. Внешние библиотеки не используются.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -e .
```

Можно запускать и без установки пакета: `main.py` автоматически добавляет каталог `src` в путь импорта.

## 5. Режимы работы

- `process` — собирает конвейер из выбранных фабрик и сохраняет обработанные ингредиенты.
- `analyze` — применяет выбранные операции через класс `Recipe`, затем показывает размер и историю.
- `stats` — выводит количество ингредиентов, количество уникальных названий, число повторов и долю уникальных ингредиентов.

Если ни один параметр преобразования не задан, программа предупреждает об этом и возвращает исходные данные.

## 6. Аргументы CLI

| Аргумент | Тип | Назначение |
|---|---|---|
| `-i`, `--input` | str, обязательный | Путь к входному TXT-файлу |
| `-o`, `--output` | str | Путь к выходному файлу, по умолчанию `data/output.txt` |
| `-m`, `--mode` | выбор | `process`, `analyze` или `stats` |
| `-v`, `--verbose` | флаг | Подробный вывод шагов конвейера |
| `--thickness` | int | Толщина нарезки в миллиметрах |
| `--sauce` | str | Название соуса |
| `--temperature` | int | Температура нагрева в градусах Цельсия |
| `-h`, `--help` | флаг | Показать справку |

## 7. Примеры запуска

Показать справку:

```bash
python main.py --help
```

Применить все три преобразования:

```bash
python main.py -i data/input.txt -o data/output.txt --mode process --thickness 5 --sauce soy_sauce --temperature 180 -v
```

Применить только нарезку и нагрев:

```bash
python main.py -i data/input.txt --mode process --thickness 3 --temperature 200
```

Запустить анализатор:

```bash
python main.py -i data/input.txt --mode analyze --thickness 5 --sauce soy_sauce
```

Получить статистику:

```bash
python main.py -i data/input.txt --mode stats
```

Запуск установленной команды после `pip install -e .`:

```bash
culinary -i data/input.txt --mode process --thickness 5
```

## 8. Работа с файлами и коды выхода

| Ситуация | Код |
|---|---:|
| Успешная работа | 0 |
| Файл не существует, путь указывает на папку или нет прав на чтение | 1 |
| Нет прав на запись | 2 |
| Ошибка кодировки или некорректный формат данных | 3 |

Пустой входной файл считается предупреждением, а не ошибкой. Выходная директория создаётся автоматически. Журнал дополняется в `data/app.log`.

## 9. Запуск тестов

Из корня проекта:

```bash
python -m unittest discover tests -v
```

## 10. Автор и группа

Автор: **Билас Злата**  
Группа: **ИТ-4**

## Git и публикация


```bash
git init
git branch -M main
git add .gitignore README.md LICENSE requirements.txt pyproject.toml
git commit -m "chore: initialize culinary CLI project"

git checkout -b feature/refactoring
git add src/
git commit -m "refactor: split LR8 code into culinary modules"
git add tests/
git commit -m "test: add unit tests for factories and pipeline"
git checkout main
git merge --no-ff feature/refactoring -m "merge: integrate refactoring"

git checkout -b feature/cli
git add main.py src/culinarycli/cli.py
git commit -m "feat: add command line interface"
git add data/input.txt examples/
git commit -m "chore: add sample ingredient data and demo"
git checkout main
git merge --no-ff feature/cli -m "merge: integrate CLI"

git add README.md pyproject.toml
git commit -m "docs: describe installation and CLI usage"

git remote add origin https://github.com/qwsi09/culinary-cli-lr11.git
git push -u origin main
git push -u origin feature/refactoring
git push -u origin feature/cli
git log --graph --oneline --all
```

## 11. Логирование (ЛР 11)

Логирование настраивается в модуле `src/culinarycli/logger.py` функцией `setup_logging()`.
Сообщения одновременно выводятся в консоль и дописываются в `data/app.log` (режим `a`).

Используются уровни:
- `DEBUG` — подробные сведения о выполнении операций; отображаются в консоли только с `-v`.
- `INFO` — обычные сообщения о запуске, обработке и результатах.
- `WARNING` — предупреждения, например пустой входной файл или отсутствие операций.
- `ERROR` — ошибки чтения и записи файлов.

Пример запуска с подробными сообщениями:

```bash
python main.py -i data/input.txt --mode process --thickness 5 --sauce soy_sauce --temperature 180 --verbose
```

Журнал сохраняется в `data/app.log`. Файл не перезаписывается при новом запуске.

## 12. Отладка (ЛР 11, Closure_3)

Исправленный вариантный скрипт находится в `closure_3_fixed.py`. Для проверки через VS Code:
1. Откройте `closure_3_fixed.py`.
2. Установите точки останова в `create_slicer`, `create_marinator`, `create_heater`, `create_pipeline`, `Recipe.__init__`, `Recipe.__str__` и `CookingPipeline.process`.
3. Запустите файл клавишей `F5`.
4. Используйте `Step Over (F10)` и `Step Into (F11)`, просматривайте значения `ingredients`, `result`, `operations`, `history`, `current`.
5. Убедитесь, что после исправлений возвращается список ингредиентов, а не число.

В отчёте к ЛР 11 приведены проявления и исправления семи дефектов. При сдаче необходимо выполнить этот пошаговый проход в IDE и сделать скриншоты точек останова/переменных.

## 13. Профилирование (ЛР 11)

Скрипт измерений: `scripts/profile_project.py`. Запуск:

```bash
python scripts/profile_project.py
```

Для профилирования запуска программы напрямую:

```bash
python -m cProfile -s cumulative main.py -i data/input.txt --mode process --thickness 5 --sauce soy_sauce --temperature 180
```

Для измерения отдельных операций используется `timeit` внутри `scripts/profile_project.py`. Скрипт сравнивает режимы `process`, `analyze` и `stats` на наборе из 1000 ингредиентов.
