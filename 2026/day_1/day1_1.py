# Part 1
from pathlib import Path

from aocd import _impartial_submit
from common.aocUtils import sort_dict_by_values

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()
)

count = {}
answer = 1

for i in [i.strip() for i in workingData]:
    count[i] = count.get(i, 0) + 1

count_keys = [int(i) for i in sort_dict_by_values(count, True).keys()]

for i in range(3):
    answer *= count_keys[i]

# uncomment when ready to submit
# _impartial_submit(answer, day=1, year=2026)
