#####
# Year 2026, Day 01, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> list[int]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        return [int(l) for l in input_values]

def get_result(input: list[int]) -> str:
    counts = {}
    for i in input:
        if i  in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    result = sorted(counts.items(), key=lambda item: item[1])
    return result[-1][0] * result[-2][0] * result[-3][0]

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
