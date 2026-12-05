#####
# Year 2026, Day 04, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> list[str]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        return input_values

def get_result(input: list[str]) -> str:
    instruction_count = 0

    for barcode in input:
        for width in range(1, len(barcode) + 1):
            found = True

            for start in range(width):
                if len({barcode[i] for i in range(start, len(barcode), width) if barcode[i] != '?'}) > 1:
                    found = False
                    break

            if found:
                instruction_count += width
                break

    return instruction_count

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
