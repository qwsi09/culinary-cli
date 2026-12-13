#!/usr/bin/env bash
set -e

python main.py --help
python main.py -i data/input.txt --mode process --thickness 5 --sauce soy_sauce --temperature 180 -v
python main.py -i data/input.txt --mode analyze --thickness 3 --temperature 200
python main.py -i data/input.txt --mode stats
