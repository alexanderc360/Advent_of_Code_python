# Part 2
from aocd import _impartial_submit

input = open("./2025/day_6/input.txt")
example = open("./2025/day_6/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example

problems, cur_prob = [], []
for i, n in enumerate(workingData[0]):
    number = "".join([j[i] for j in workingData[:-1]])
    if number.strip():
        cur_prob.append(int(number))
    else:
        problems.append(cur_prob)
        cur_prob = []

answer = 0
start = {"+": 0, "*": 1}
ops = [o for o in workingData[-1] if o.strip()]
for i, p in enumerate(problems):
    cur = start[ops[i]]
    for num in p:
        cur = cur + num if ops[i] == "+" else cur * num
    answer += cur

print(answer)
# uncomment when ready to submit
# _impartial_submit(answer, day=6, year=2025)
