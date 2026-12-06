def stripped_lines(text):
    return [line.strip() for line in text.splitlines()]


def character_grid(text):
    return [list(line) for line in text.splitlines()]
