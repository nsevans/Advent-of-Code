#####
# Year 2026, Day 09, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver

def prepare_data(context: PuzzleContext) -> list[list[str]]:
    with open(context.input_file) as file:
        input_values = file.read()
        return [[c for c in line] for line in input_values.split('\n')]

def get_result(input: list[list[str]]) -> str:
    U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
    directions = {'|':{U,D}, '-':{L,R}, 'F':{D,R}, '7':{D,L}, 'L':{U,R}, 'J':{U,L}, '.':{U,D,L,R}, '#':{}}
    initial_graph = {
        (r,c): {(r + dir[0], c + dir[1]) for dir in directions[char] if 0 <= r + dir[0] < len(input) and 0 <= c + dir[1] < len(line)}
        for r, line in enumerate(input)
        for c, char in enumerate(line)}

    graph = wave_function_collapse(initial_graph)

    print_times = {'.': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    total_print_time = 0
    for key in graph:
        for dir in directions:
            if directions[dir] == {get_direction(q, key) for q in graph[key]}:
                total_print_time += print_times[dir] * (1 + key[0] + (key[1] * 1000))
    return total_print_time

def wave_function_collapse(graph: dict[tuple[int, int], set[tuple[int, int]]]) -> dict[tuple[int, int], set[tuple[int, int]]]:
    previous_graph = {}
    while previous_graph != graph:
        previous_graph = graph.copy()

        for key in graph:
            if len(graph[key]) == 2:
                continue

            graph[key] = {q for q in graph[key] if q in graph and key in graph[q]}
            options = {q for q in graph[key] if len(graph[q]) == 2}

            if len(options) == 2:
                graph[key] = options

            if len(options) == 1:
                a = key
                (b,) = options
                while len(graph[b]) == 2:
                    a, (b,) = b, graph[b] - {a}
                graph[key]  -= {b}

    return graph

def get_direction(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] - b[0], a[1] - b[1])

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
