# Part 2
from aocd import _impartial_submit

input = open("./2025/day_4/input.txt")
example = open("./2025/day_4/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example


def adj(grid, y, x):
    count = 0
    len_y, len_x = len(grid), len(grid[0])
    for i in range(y - 1, y + 2):
        for j in range(x - 1, x + 2):
            if 0 <= i < len_y and 0 <= j < len_x:
                if (i, j) != (y, x):
                    if grid[i][j] == "@":
                        count += 1
    return count


def round(rolls, grid):
    removed = 0
    to_remove = []
    for y, x in rolls:
        if adj(grid, y, x) < 4 and grid[y][x] == "@":
            removed += 1
            to_remove.append((y, x))

    for y, x in to_remove:
        grid[y][x] = "."
    return removed


rolls = set()
grid = []
for line in workingData:
    grid.append(list(line.strip()))

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "@":
            rolls.add((i, j))
answer = 0
count = 0
while True:
    result = round(rolls, grid)
    answer += result
    if result == 0:
        break


# uncomment when ready to submit
_impartial_submit(answer, day=4, year=2025)
