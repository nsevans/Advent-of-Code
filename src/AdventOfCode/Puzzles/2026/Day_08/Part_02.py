#####
# Year 2026, Day 08, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> tuple[str, int, int]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        seed, start, length = [line.split()[-1] for line in input_values]
        return (seed, int(start) + 100_000_000_000_000, int(length))

def get_result(input: tuple[str, int, int]) -> str:
    seed = input[0]
    start = input[1]
    length = input[2]
    return ''.join(map(lambda i: get_password_letter(seed, i), range(start, start + length)))

def get_password_letter(seed: str, index: int) -> str:
    while index > len(seed):
        index = index - len(seed)
        chunk = round((2 * index) ** 0.5)
        index = chunk * (chunk + 1) // 2 - index + chunk
    return seed[index - 1]


if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
