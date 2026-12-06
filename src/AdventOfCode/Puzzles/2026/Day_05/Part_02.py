#####
# Year 2026, Day 05, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
from collections import deque

def prepare_data(context: PuzzleContext) -> list[str]:
    with open(context.input_file) as file:
        input_values = file.read().split(' ')
        return list(sorted([i.replace('[', '').replace(']', '') for i in input_values], key=len))

def get_result(input: list[str]) -> str:
    value_queue = deque([0])
    results = set()

    while value_queue:
        current_value = value_queue.popleft()
        if current_value in results:
            continue

        results.add(current_value)
        for button in input:
            result = get_operation_result(current_value, button)
            if result < 10_000:
                value_queue.append(result)

    return sum(results)

def get_operation_result(value: int, operation: str) -> int:

    if operation == 'bksp':
        return 0 if value <= 9 else value//10

    if operation == 'oct':
        return int(oct(value)[2:])

    if len(operation) == 1:
        return (value * 10) + int(operation)

    if len(operation) == 2:
        if operation[0] == '*':
            return value * int(operation[1])
        if operation[0] == '/':
            return value // int(operation[1])

    if len(operation) == 4 and operation[1:3] == '->':
        return int(str(value).replace(operation[0], operation[3]))

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
