# Part 1
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from aocd import _impartial_submit
from common.aocUtils import sort_dict_by_values

INPUT = ROOT / "2026/day_1/input.txt"
EXAMPLE = ROOT / "2026/day_1/example.txt"
EXAMPLE_ANSWERS = ROOT / "2026/day_1/exampleAnswers.txt"

os.system(f'aocd 2026 1 > "{INPUT}"')
os.system(f'aocd 2026 1 -e > "{EXAMPLE_ANSWERS}"')

input = open(INPUT)
example = open(EXAMPLE)

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example

count = {}
answer = 1


for i in [i.strip() for i in workingData]:
    count[i] = count.get(i, 0) + 1

count_keys = [int(i) for i in sort_dict_by_values(count, True).keys()]

for i in range(3):
    answer *= count_keys[i]

print(answer)
# uncomment when ready to submit
# _impartial_submit(answer, day=1, year=2026)
