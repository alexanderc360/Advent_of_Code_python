# Part 1
import os
import re
from aocd import _impartial_submit

os.system("aocd 2025 5 > ./2025/day_5/input.txt")
os.system("aocd 2025 5 -e > ./2025/day_5/exampleAnswers.txt")

input = open("./2025/day_5/input.txt")
example = open("./2025/day_5/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example

bounds = [
    (int(l), int(u))
    for line in workingData
    for l, u in re.findall(r"(\d+)-(\d+)", line)
]
items = [
    int(i)
    for line in workingData[len(bounds) + 1 :]
    for i in re.findall(r"(\d+)", line)
]

answer = len([num for num in items if any(l <= num <= u for l, u in bounds)])
print(answer)

# uncomment when ready to submit
# _impartial_submit(answer, day=5, year=2025)
