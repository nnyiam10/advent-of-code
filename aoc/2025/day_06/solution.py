"""
Advent of Code 2025
--- Day 6: Trash Compactor ---
"""


from aoc.utils.parsing import character_grid


def parse(text):
    return [line.split() for line in text.splitlines()], character_grid(text)


OPERATIONS = {
    '+': lambda x, y: x + y,
    '*': lambda x, y: x * y,
}

def part1(grids):
    puzzle_input, _ = grids
    nums = [int(num) for num in puzzle_input[0]]
    m, n = len(puzzle_input)-1, len(puzzle_input[0])
    for i in range(1, m):
        for j in range(n):
            op = puzzle_input[-1][j]
            nums[j] = OPERATIONS[op](nums[j], int(puzzle_input[i][j]))
    return sum(nums)


def part2(grids):
    _, puzzle_input = grids
    m, n = len(puzzle_input), len(puzzle_input[0])
    nums = []
    curr_op = None
    num = None

    for j in range(n):
        num_str = ''
        for i in range(m):
            if i == m-1 and (puzzle_input[i][j] == "+" or puzzle_input[i][j] == "*"):
                curr_op = puzzle_input[i][j]
                if num:
                    nums.append(num)
                num = int(num_str)
            
            elif i == m-1:
                if num_str:
                    num = OPERATIONS[curr_op](num, int(num_str))
                
            elif puzzle_input[i][j].strip():
                num_str += puzzle_input[i][j]
    nums.append(num)
    return sum(nums)
