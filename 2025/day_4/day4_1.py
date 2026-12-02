# Part 1
import os
from aocd import _impartial_submit

os.system("aocd 2025 4 > ./2025/day_4/input.txt")
os.system("aocd 2025 4 -e > ./2025/day_4/exampleAnswers.txt")

input = open("./2025/day_4/input.txt")
example = open("./2025/day_4/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example


def adj(grid, y, x):
    count = 0
    len_y, len_x = len(grid), len(grid[0])
    # for i in grid:
    #     print(i)
    # print(len_y, len_x)
    for i in range(y - 1, y + 2):
        for j in range(x - 1, x + 2):
            if 0 <= i < len_y and 0 <= j < len_x:
                # print(i, j)

                # print("x" if (i == y and j == x) else grid[i][j], end=" ")
                if (i, j) != (y, x):
                    if grid[i][j] == "@":
                        count += 1
        # print()
    return count


rolls = set()
grid = []
for line in workingData:
    grid.append(list(line.strip()))

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "@":
            rolls.add((i, j))
answer = 0
for y, x in rolls:
    if adj(grid, y, x) < 4:
        answer += 1

print(answer)

# uncomment when ready to submit
_impartial_submit(answer, day=4, year=2025)
