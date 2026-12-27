"""Точка входа CLI-утилиты Culinary CLI.Запускает программу"""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent   #определяет, где находится сам main.py
SRC_DIR = ROOT_DIR / "src"    #создаём путь к папке src
if str(SRC_DIR) not in sys.path:   #проверяет, есть ли путь к папке src в списке sys.path
    sys.path.insert(0, str(SRC_DIR))      #Добавь путь к папке src в начало списка путей, по которым питон ищет модули

from culinarycli.cli import main      #импорт основной функции


if __name__ == "__main__":    #проверяет, был ли файл запущен напрямую или импортирован из другого файла
    sys.exit(main())    #Запуск программы и sys.exit()
