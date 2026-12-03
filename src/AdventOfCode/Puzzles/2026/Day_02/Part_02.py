#####
# Year 2026, Day 02, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
from itertools import pairwise

def prepare_data(context: PuzzleContext) -> str:
    with open(context.input_file) as file:
        input_values = file.read()
        return input_values

def get_result(input: str) -> str:
    waypoint_pattern = 'roygbv'
    starting_waypoint = waypoint_pattern[0]
    waypoint_counts = []

    # count number of each letter in the input, and order by greatest distance apart (reverse order of pattern, still starting at 'r')
    max_length_pattern = 'rvbgyo'
    for p in max_length_pattern:
        waypoint_counts.append((p, input.count(p)))

    distance = get_distance(starting_waypoint, waypoint_counts[0][0], waypoint_pattern) + ((waypoint_counts[0][1] - 1) * 6)
    for (k1, _), (k2, v2) in pairwise(waypoint_counts):
        distance += get_distance(k1, k2, waypoint_pattern) + ((v2 - 1) * 6)

    return distance

def get_distance(value1, value2, pattern):
    index1 = pattern.index(value1)
    index2 = pattern.index(value2)
    return index2 - index1 if index2 > index1 else (len(pattern) - index1) + index2

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
