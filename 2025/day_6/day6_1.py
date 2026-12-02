# Part 1
import os
from aocd import _impartial_submit

os.system("aocd 2025 6 > ./2025/day_6/input.txt")
os.system("aocd 2025 6 -e > ./2025/day_6/exampleAnswers.txt")

input = open("./2025/day_6/input.txt")
example = open("./2025/day_6/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example


nums = []
for i, line in enumerate(workingData):
    nums.append(list(line.split()))


answer = 0
for i in range(len(nums[0])):
    op = nums[-1][i]
    cur = 0 if op == "+" else 1
    for j in range(len(nums) - 1):
        cur = cur + int(nums[j][i]) if op == "+" else cur * int(nums[j][i])
    answer += cur

print(answer)
# uncomment when ready to submit
_impartial_submit(answer, day=6, year=2025)
