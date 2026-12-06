"""
Advent of Code 2022
--- Day 4: Camp Cleanup ---
"""


from aoc.utils.parsing import stripped_lines


def parse(text):
    return stripped_lines(text)


def part1(puzzle_input):
    contained = 0
    for pair in puzzle_input:
        (a,b), (c,d) = [map(int, r.split("-")) for r in pair.split(",")]

        if (a <= c and d <= b) or (c <= a and b <= d):
            contained += 1
    return contained

def part2(puzzle_input):
    overlap = 0
    for pair in puzzle_input:
        (a,b), (c,d) = [map(int, r.split("-")) for r in pair.split(",")]
        if b >= c and a <= d:
            overlap += 1
    return overlap
