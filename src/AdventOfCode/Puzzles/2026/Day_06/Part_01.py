#####
# Year 2026, Day 06, Part 01
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
from collections import deque

def prepare_data(context: PuzzleContext) -> dict[int, list[int]]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        adjacents = {}
        for line in input_values:
            k,vs = line.split('-')
            vs = vs.split(',')
            adjacents[int(k)] = set([int(v) for v in vs])
        for k,vs in list(adjacents.items()):
            for v in vs:
                adjacents.setdefault(int(v), set()).add(int(k))
        return adjacents

def get_result(input: dict[int, list[int]]) -> str:
    corners = [k for k, v in input.items() if len(v) == 2]
    assert len(corners) == 4

    # Store distances to each point from each corner
    corner_distances = dict((c, [(c, 0)]) for c in corners)

    # Iterate over each node, finding the center node where the distances from each corner are equal
    # since we know the graph is a square.
    for k in input.keys():
        if k not in corners:
            corner1 = get_shortest_distance(input, corner_distances, corners[0], k)
            if corner1 == -1:
                continue
            if get_shortest_distance(input, corner_distances, corners[1], k) != corner1:
                continue
            if get_shortest_distance(input, corner_distances, corners[2], k) != corner1:
                continue
            if get_shortest_distance(input, corner_distances, corners[3], k) != corner1:
                continue
            return k

    return -1

def get_shortest_distance(graph: dict[int, list[int]], corner_distances: dict[int, set[tuple[int]]], starting_corner: int, target: int):
    if starting_corner == target:
        return 0

    if dist:= next((i[1] for i in corner_distances[starting_corner] if i[0] == target), None):
        return dist

    visited = {starting_corner}
    queue = deque([(starting_corner, 0)])

    while queue:
        node, dist = queue.popleft()
        if node == target:
            corner_distances[starting_corner].append((node, dist))
            return dist

        for n in graph.get(node, []):
            if n not in visited:
                visited.add(n)
                queue.append((n, dist + 1))
                corner_distances[starting_corner].append((n, dist + 1))

    return -1


if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
