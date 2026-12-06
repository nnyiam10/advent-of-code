"""
Advent of Code 2026
--- Day 1: Dusty Sled ---
"""

from collections import Counter


def parse(text):
    return [int(line) for line in text.splitlines()]


def part1(puzzle_input):
    top_3 = [num for num, count in Counter(puzzle_input).most_common(3)]
    return top_3[0] * top_3[1] * top_3[2]

def part2(puzzle_input):
    freq = [num for num, count in Counter(puzzle_input).most_common()]
    return freq[-1] * freq[-2] * freq[-3]
