"""
Advent of Code 2026
--- Day 1: Dusty Sled ---
"""

from pathlib import Path
from aoc.utils.parsing import read_int_lines
from collections import Counter

def part1(puzzle_input):
    top_3 = [num for num, count in Counter(puzzle_input).most_common(3)]
    return top_3[0] * top_3[1] * top_3[2]

def part2(puzzle_input):
    freq = [num for num, count in Counter(puzzle_input).most_common()]
    return freq[-1] * freq[-2] * freq[-3]

def main():
    input_path = Path(__file__).parent / "input.txt"
    puzzle_input = read_int_lines(input_path)

    print(part1(puzzle_input))
    print(part2(puzzle_input))

if __name__ == "__main__":
    main()
