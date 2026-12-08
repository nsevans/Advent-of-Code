#####
# Year 2026, Day 08, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> tuple[str, int, int]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        seed, start, length = [line.split()[-1] for line in input_values]
        return (seed, int(start), int(length))

def get_result(input: tuple[str, int, int]) -> str:
    seed = expand_seed(input[0], input[1] + input[2])
    return seed[input[1] - 1:input[1] + input[2] - 1]

def expand_seed(seed: str, length: int) -> str:
    expanded_seed = seed
    step = 1
    while len(expanded_seed) <= length:
        expanded_seed += expanded_seed[step-1:step*2-1][::-1]
        step += 1

    return expanded_seed

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
