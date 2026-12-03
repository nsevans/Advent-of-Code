#####
# Year 2026, Day 03, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
import math

def prepare_data(context: PuzzleContext) -> list[list[str]]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        return [list(l) for l in input_values]

def get_result(input: list[list[str]]) -> str:
    coords = set()
    for y in range(0, len(input)):
        for x in range(0, len(input[y])):
            if input[y][x] == '#':
                coords.add((x, y))

    square_count = 0
    for (x1, y1) in coords:
        # Get all possible candidates (anything to the right of x1 and anything equal to or lower than y1)
        candidates = [c for c in coords if c[0] > x1 and c[1] >= y1]
        for (x2, y2) in candidates:
            vectorY = y2 - y1
            vectorX = x2 - x1
            # Check that the rotated points that would form the square are also in the coordinates set
            if (x1 + vectorY, y1 - vectorX) in coords and (x2 + vectorY, y2 - vectorX) in coords:
                square_count += 1
    return square_count


if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
