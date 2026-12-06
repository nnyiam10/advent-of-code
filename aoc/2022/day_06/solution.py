"""
Advent of Code 2022
--- Day 6: Tuning Trouble ---
"""


def parse(text):
    return text.strip()


def parts(puzzle_input, part=1):
    seen = set()
    l = 0
    offset = 4 if part == 1 else 14
    for r in range(len(puzzle_input)):
        if r - l == offset:
            return r
        
        char = puzzle_input[r]
        if char in seen:
            while l < r and puzzle_input[l] != char:
                seen.remove(puzzle_input[l])
                l += 1
            l += 1
        else:
            seen.add(puzzle_input[r])


def part1(puzzle_input):
    return parts(puzzle_input, 1)


def part2(puzzle_input):
    return parts(puzzle_input, 2)
