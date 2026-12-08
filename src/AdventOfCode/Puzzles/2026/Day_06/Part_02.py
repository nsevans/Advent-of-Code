#####
# Year 2026, Day 06, Part 02
#

# 35, 57

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
from collections import deque, defaultdict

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
    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    corners = [c for c in input if len(input[c]) == 2]
    corner_distances: list[defaultdict] = [get_all_distances(input, corner) for corner in corners]

    offsets = []
    for corner_distance in corner_distances:
        for s in (1, -1):
            if corner_distance[3] - corner_distance[1] == s * (anchors[3][1] - anchors[1][1]) + (anchors[3][0] - anchors[1][0]):
                offsets.append(corner_distance[2026] - corner_distance[1])
                if (len(offsets) == 2):
                    break
        if (len(offsets) == 2):
            break

    coords = ((offsets[0] + offsets[1]) // 2 + anchors[1][0], (offsets[0] - offsets[1]) // 2 + anchors[1][1])
    return ','.join([str(c) for c in coords])

def get_all_distances(graph: dict[int, list[int]], anchor: int):
    queue, distances = {anchor}, defaultdict(lambda: distance, {anchor: 0})
    for distance in range(1, len(graph)):
        queue = {edge for node in queue for edge in graph[node] if distances[edge] == distance}
    return distances

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
