# Part 2
import re
from aocd import _impartial_submit

input = open("./2025/day_5/input.txt")
example = open("./2025/day_5/example.txt")

workingData = input.readlines()  # uncomment to try input
workingData = example.readlines()  # uncomment to try example


bounds = sorted(
    [
        (int(l), int(u))
        for line in workingData
        for l, u in re.findall(r"(\d+)-(\d+)", line)
    ],
    key=lambda t: t[0],
)

no_overlap = [bounds[0]]
for lower, upper in bounds[1:]:
    cur_start, cur_stop = no_overlap[-1]
    if lower <= cur_stop:
        no_overlap[-1] = (cur_start, max(cur_stop, upper))
    else:
        no_overlap.append((lower, upper))

answer = sum([y - x + 1 for x, y in no_overlap])
print(answer)

# uncomment when ready to submit
# _impartial_submit(answer, day=5, year=2025)

