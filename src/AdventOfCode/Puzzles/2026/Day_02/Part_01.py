#####
# Year 2026, Day 02, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> list[str]:
    with open(context.input_file) as file:
        input_values = file.read()
        return list(input_values)

def get_result(input: list[str]) -> str:
    distance = 0
    pattern = 'roygbv'
    current_position = 0

    for i in input:
        next_position = pattern.index(i)
        move_distance = next_position - current_position if current_position < next_position else (len(pattern) - current_position) + next_position
        distance += move_distance
        current_position = next_position

    return distance

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
