# Part 2
from pathlib import Path

from aocd import _impartial_submit

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()[0]
)


waypoints = "roygbv"
occur = {l: workingData.count(l) for l in waypoints}
cur = distance = 0
for i in range(len(workingData)):
    for j in range(len(waypoints), 0, -1):
        far = waypoints[(cur + j) % len(waypoints)]
        if occur[far] > 0:
            cur = waypoints.find(far)
            occur[far] -= 1
            distance += j
            break
print(distance)

# _impartial_submit(distance, day=2, year=2026)
