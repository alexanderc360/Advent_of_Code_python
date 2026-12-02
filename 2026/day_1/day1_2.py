# Part 2
from pathlib import Path

from aocd import _impartial_submit

workingData = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").splitlines()
# workingData = Path(__file__).with_name("example.txt").read_text(encoding="utf-8").splitlines()


count = {}
answer = 1


for i in [i.strip() for i in workingData]:
    count[i] = count.get(i, 0) + 1

count_keys = [int(i) for i in sort_dict_by_values(count).keys()]


for i in range(3):
    answer *= count_keys[i]

print(answer)

# uncomment when ready to submit
# _impartial_submit(answer, day=1, year=2026)
