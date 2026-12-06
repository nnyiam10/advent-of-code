from argparse import ArgumentParser
from importlib import import_module
from pathlib import Path


def main():
    parser = ArgumentParser(description="Run an Advent of Code solution.")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("--example", action="store_true", help="Use example.txt as input.")
    args = parser.parse_args()

    day_folder = f"day_{args.day:02d}"
    puzzle_dir = Path(__file__).resolve().parent / str(args.year) / day_folder
    if not (puzzle_dir / "solution.py").is_file():
        parser.error(f"No solution for {args.year} day {args.day}.")

    input_path = puzzle_dir / ("example.txt" if args.example else "input.txt")
    try:
        text = input_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"Missing input file: {input_path}")

    solution = import_module(f"aoc.{args.year}.{day_folder}.solution")
    puzzle_input = solution.parse(text)
    print(solution.part1(puzzle_input))
    print(solution.part2(puzzle_input))


if __name__ == "__main__":
    main()
