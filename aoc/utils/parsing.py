from pathlib import Path
from typing import Union

PathLike = Union[str, Path]

def read_lines(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [line.strip() for line in f]

def read_int_lines(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [int(line.strip()) for line in f]

def read_lines_raw(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [line for line in f]

def read_raw(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return f.read().strip()

def read_grid_from_file(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [[int(char) for char in line.strip()] for line in f]

def read_text_grid_from_file(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [[char for char in line.strip('\n')] for line in f]

def read_text_grid_from_file_with_split(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        return [line.split() for line in f]

def read_day12_input(filename: PathLike):
    path = Path(filename)
    with path.open() as f:
        lines = [line.rstrip("\n") for line in f]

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


