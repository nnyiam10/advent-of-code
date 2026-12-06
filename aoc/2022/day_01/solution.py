"""
Advent of Code 2022
--- Day 1: Calorie Counting ---
"""

from heapq import nlargest


from aoc.utils.parsing import stripped_lines


def parse(text):
    return stripped_lines(text)


def top_three(input):
    calorie_totals = []
    curr_cals = 0

    for line in input:
        if line == "":
            calorie_totals.append(curr_cals)
            curr_cals = 0
        else:
            curr_cals += int(line)

    if curr_cals > 0:
        calorie_totals.append(curr_cals)
    return nlargest(3, calorie_totals)


def part1(puzzle_input):
    return max(top_three(puzzle_input))


def part2(puzzle_input):
    return sum(top_three(puzzle_input))
