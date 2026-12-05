#####
# Year 2026, Day 04, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> str:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        return ''.join(input_values)

def get_result(input: list[str]) -> str:
    instruction_count = 0
    for width in range(1, len(input) + 1):
        found = True

        for start in range(width):
            if len({input[i] for i in range(start, len(input), width) if input[i] != '?'}) > 1:
                found = False
                break

        if found:
            instruction_count += width
            break
    return instruction_count

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
