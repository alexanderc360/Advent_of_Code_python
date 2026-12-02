# Part 1
import os
from aocd import _impartial_submit

os.system("aocd 2025 7 > ./2025/day_7/input.txt")
os.system("aocd 2025 7 -e > ./2025/day_7/exampleAnswers.txt")

input = open("./2025/day_7/input.txt")
example = open("./2025/day_7/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example

grid = {i: line.strip() for i, line in enumerate(workingData)}
beam = {i: set() for i in grid}
beam[0].add(grid[0].find("S"))
lowest = 0
answer = 0
for i in grid:
    if i < len(grid) - 1:
        for x in beam[i]:
            if grid[i + 1][x] == ".":
                beam[i + 1].add(x)
            elif grid[i + 1][x] == "^":
                answer += 1
                beam[i + 1].add(x + 1)
                beam[i + 1].add(x - 1)
    # print(beam)


# print(beam)

print(answer)

# uncomment when ready to submit
_impartial_submit(answer, day=7, year=2025)
