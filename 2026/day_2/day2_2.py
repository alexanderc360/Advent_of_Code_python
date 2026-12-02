# Part 2
from pathlib import Path

from aocd import _impartial_submit
from day2_1 import distance_traveled

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()[0]
)


waypoints = "roygbv"
waypoints_sorted = "rvbgyo"
remain = ""
distance = cur = 0
for i in waypoints_sorted:
    occur = workingData.count(i)
    if occur > 1:
        distance += 6 * (occur - 1)
        remain += i

distance += distance_traveled(remain)
print(distance)

# _impartial_submit(distance, day=2, year=2026)
