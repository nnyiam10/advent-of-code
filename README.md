# Advent of Code
This contains my solutions across multiple years of AoC. Mainly for my own practice and experimenting with different languages.

| Year | Stars | Language | Status |
|------|-------|----------|--------|
| [2026](./aoc/2026) | ⭐ 2 | Python | In Progress |
| [2025](./aoc/2025) | ⭐ 21 | Python | In Progress |
| 2024 | — | TBD | Planned |
| 2023 | — | TBD | Planned |
| [2022](./aoc/2022) | ⭐ 20 | Python | In Progress |

## Run a solution

From the repo root, put your puzzle input in the day's folder as `input.txt` and run:

```sh
python3 -m aoc 2026 1
```

Add `--example` to run against `example.txt` in the same folder.

For a new puzzle, create `aoc/<year>/day_<DD>/solution.py` with
`parse(text)`, `part1(puzzle_input)`, and `part2(puzzle_input)`. The runner
passes the result of `parse` to both parts and prints their return values.
