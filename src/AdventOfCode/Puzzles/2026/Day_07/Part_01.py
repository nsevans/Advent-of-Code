#####
# Year 2026, Day 07, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
from collections import deque

def prepare_data(context: PuzzleContext) -> dict[str, list[any]]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        coords = [parse(line) for line in input_values]
        return dict(coords)

def parse(line: str) -> tuple[str, list[any]]:
    match line.split(' '):
        # X is at 1,1
        case k,_,_,vs: return (k, [int(v) for v in vs.split(',')])
        # X is -0,+0 from Y
        case k,_,vs1,_,vs2: return (k, [int(vs1.split(',')[0]), int(vs1.split(',')[1]), vs2])
        # X is between Y and Z
        case k,_,_,v1,_,v2: return (k, [v1,v2])

def get_result(input: dict[str, list[any]]) -> str:
    shovel_coord = get_coordinates(input, 'SHOVEL')
    return ','.join([str(x) for x in shovel_coord])

def get_coordinates(coords: dict[str, list[any]], current: str):
    current_coords = coords[current]

    # X is at 1,1
    if len(current_coords) == 2 and all([isinstance(x, int) for x in current_coords]):
        return current_coords

    # X is +0,-0 from Y
    elif len(current_coords) == 3:
        next_coords = get_coordinates(coords, current_coords[2])
        coords[current] = [current_coords[0] + next_coords[0], current_coords[1] + next_coords[1]]
    # X is between Y and Z
    else:
        next_coords1 = get_coordinates(coords, current_coords[0])
        next_coords2 = get_coordinates(coords, current_coords[1])
        coords[current] = [(next_coords1[0] + next_coords2[0]) // 2, (next_coords1[1] + next_coords2[1]) // 2]

    return coords[current]

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
