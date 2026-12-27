#!/usr/bin/env bash
set -e
#примеры команд
python main.py --help   #(Справку программы)
python main.py -i data/input.txt --mode process --thickness 5 --sauce soy_sauce --temperature 180 -v     #(Полную обработку)
python main.py -i data/input.txt --mode analyze --thickness 3 --temperature 200   #(Выбор отдельных операций)
python main.py -i data/input.txt --mode stats   #(Статистику)
