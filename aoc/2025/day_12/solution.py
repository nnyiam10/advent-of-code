def parse(text):
    lines = text.splitlines()

    shapes = []
    regions = []

    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if not line:
            i += 1
            continue

        # looking for header for shape (e.g. "0:")
        if line.endswith(":") and line[:-1].isdigit():
            i += 1
            shape = []
            while i < n and lines[i] and not lines[i].endswith(":"):
                # means we hit regions
                if 'x' in lines[i]:
                    break
                shape.append(list(lines[i]))
                i += 1
            shapes.append(shape)
        else:
            break

    while i < n:
        line = lines[i].strip()
        i += 1
        if not line:
            continue

        size_part, counts_part = line.split(":")
        w, h = map(int, size_part.split("x"))
        counts = list(map(int, counts_part.strip().split()))
        regions.append((w, h, counts))
    return shapes, regions


def part1(puzzle_input):
    shapes, regions = puzzle_input
    print(regions)
    # initial idea is to make a dictionary mapping the numbers to
    # their shapes.


def part2(puzzle_input):
    pass
