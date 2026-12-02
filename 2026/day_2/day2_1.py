# Part 1
from pathlib import Path

from aocd import _impartial_submit

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()[0]
)

waypoints = "roygbv"
cur = 0
distance = 0
for i in [waypoints.find(n) for n in workingData]:
    distance += i - cur if cur < i < len(waypoints) else i + (len(waypoints) - cur)
    cur = i

print(distance)
# _impartial_submit(distance, day=2, year=2026)
