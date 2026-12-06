"""
Advent of Code 2022
--- Day 2: Rock Paper Scissors ---
"""


from aoc.utils.parsing import stripped_lines


def parse(text):
    return stripped_lines(text)


def part1(puzzle_input):
    shape_score = {'X': 1, 'Y': 2, 'Z': 3}
    opponent_score = {
        'A': {'X': 3, 'Y': 6, 'Z': 0}, 
        'B': {'X': 0, 'Y': 3, 'Z': 6}, 
        'C': {'X': 6, 'Y': 0, 'Z': 3}
    }
    return sum(shape_score[you] + opponent_score[opponent][you] for opponent, you in map(str.split, puzzle_input))

def part2(puzzle_input):
    opposite_shape_score = {
        'A': {'X': 3, 'Y': 1, 'Z': 2},
        'B': {'X': 1, 'Y': 2, 'Z': 3},
        'C': {'X': 2, 'Y': 3, 'Z': 1}
    }
    your_score = {'X': 0, 'Y': 3, 'Z': 6}
    return sum(opposite_shape_score[opponent][you] + your_score[you] for opponent, you in map(str.split, puzzle_input))
