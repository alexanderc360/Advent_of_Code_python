# Part 1
from pathlib import Path

from aocd import _impartial_submit

import re

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()
)

largest = 0
X = Y = 0

coords = [
    tuple(map(int, re.fullmatch(r"(\d+),(\d+)", line.strip()).groups()))
    for line in workingData
]
for n, i in enumerate(coords):
    x, y = i
    for n2, j in enumerate(coords[n + 1 :]):
        x2, y2 = j
        if not (x == x2 and y == y2):
            size = (abs(x2 - x) + 1) * (abs(y2 - y) + 1)
            if size >= largest:
                largest = size
print(largest)
# _impartial_submit(largest, day=9, year=2025)
