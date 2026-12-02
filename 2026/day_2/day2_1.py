# Part 1
from pathlib import Path

from aocd import _impartial_submit

input_file = "input.txt"
# input_file = "example.txt"
workingData = (
    Path(__file__).with_name(input_file).read_text(encoding="utf-8").splitlines()[0]
)


def distance_traveled(data, waypoints="roygbv"):
    cur = distance = 0
    for i in [waypoints.find(n) for n in data]:
        distance += i - cur if cur < i < len(waypoints) else i + (len(waypoints) - cur)
        cur = i
    return distance

# _impartial_submit(distance_traveled(workingData), day=2, year=2026)
