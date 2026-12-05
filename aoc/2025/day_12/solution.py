from pathlib import Path
from aoc.utils.parsing import read_day12_input

def part1(puzzle_input):
    shapes, regions = puzzle_input
    print(regions)
    # initial idea is to make a dictionary mapping the numbers to
    # their shapes.


def part2(puzzle_input):
    pass


def main():
    input_path = Path(__file__).parent / "input.txt"
    puzzle_input = read_day12_input(input_path)

    print(part1(puzzle_input))
    print(part2(puzzle_input))

if __name__ == "__main__":
    main()
