"""
Advent of Code 2026
--- Day 2: Fulminating Farmland ---
"""

from collections import defaultdict

def parse(text):
    return text.strip()

def part1(puzzle_input):
    COLOR_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    n = len(puzzle_input)
    res = i = 0
    curr = 0
    while i < n:
        nxt = COLOR_MAP[puzzle_input[i]]
        res += nxt - curr if nxt > curr else nxt - curr + 6
        curr = nxt
        i += 1
    return res

def part2(puzzle_input):
    NUMBER_TO_COLOR = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}
    d = defaultdict(int)
    for char in puzzle_input:
        d[char] += 1
    
    curr = 0
    res = 0
    while len(d) > 0:
        nxt = curr
        seen = False
        while not seen:
            color = NUMBER_TO_COLOR[nxt]
            if color in d:
                d[color] -= 1
                seen = True
                if d[color] == 0:
                    del d[color]
            else:
                nxt = (nxt - 1) % 6
        res += nxt - curr if nxt > curr else nxt - curr + 6
        curr = nxt
    return res

                



