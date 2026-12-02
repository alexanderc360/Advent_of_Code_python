# Part 1
import os
from re import A
from aocd import _impartial_submit

os.system("aocd 2024 11 > ./2024/day_11/input.txt")
os.system("aocd 2024 11 -e > ./2024/day_11/exampleAnswers.txt")

input = open("./2024/day_11/input.txt")
example = open("./2024/day_11/example.txt")

workingData = input.readlines()  # uncomment to try input
# workingData = example.readlines()  # uncomment to try example ANSWER:55312


def change(stone: str) -> list[str]:
    """
    Change the stone based on a list of rules.
    The rules are as follows:
    - If the stone is 0, return 1.
    - If the stone is even, split it in half and return the two halves.
    - If the stone is odd, multiply it by 2024 and return the result.
    Args:
        stone (str): The stone to change.
    """
    length = len(stone)
    if stone[0] == "0":
        return ["1"]
    elif length % 2 == 0:
        return [stone[:length // 2], stone[length // 2:]]
    else:
        return [f"{int(stone) * 2024}"]


def blink(stones: list[str]) -> list[str]:
    """
    Blink the stones in the list.
    Args:
        stones (list[str]): The list of stones to blink.
    """

    newStones = []
    for i in stones:
        newStones.extend([f"{int(s)}" for s in change(i)])
    return newStones


stones = workingData[0].split()

lens = []
for i in range(25):
    stones = blink(stones)
    lens.append(len(stones))
answer = len(stones)


# uncomment when ready to submit
# _impartial_submit(answer, day=11, year=2024)
