#####
# Year 2026, Day 07, Part 02
#

import sys
sys.path += './AdventOfCode/Common/Python'
from Common.Python.utils.PuzzleContext import PuzzleContext
from Common.Python.utils import SolveWrapper as solver
import z3

def prepare_data(context: PuzzleContext) -> list[str]:
    with open(context.input_file) as file:
        input_values = file.read().split('\n')
        return input_values

def parse(line: str) -> tuple[str, list[any]]:
    match line.split(' '):
        # X is at 1,1
        case k,_,_,vs: return (k, [int(v) for v in vs.split(',')])
        # X is -0,+0 from Y
        case k,_,vs1,_,vs2: return (k, [int(vs1.split(',')[0]), int(vs1.split(',')[1]), vs2])
        # X is between Y and Z
        case k,_,_,v1,_,v2: return (k, [v1,v2])
        case _: print(f"FAILED: {line}"); return None

def get_result(input: list[str]) -> str:
    z3_solver = z3.Solver()
    P = lambda S: z3.Reals(f"{S}_x {S}_y")
    for line in input:
        match line.split():
            # X is at 1,1
            case key,_,_,xy:
                z3_solver.add(*(p == int(v) for p, v in zip(P(key), xy.split(','))))
            # X is -0,+0 from Y
            case key,_,dxy,_,c:
                z3_solver.add(*(p == q + int(v) for p, q, v in zip(P(key), P(c), dxy.split(','))))
            # X is between Y and Z
            case key,_,_,b,_,c:
                z3_solver.add(*(2 * p == q + r for p, q, r in zip(P(key), P(b), P(c))))
            case _:
                print(line)
                assert False

    assert z3_solver.check() == z3.sat
    model = z3_solver.model()
    return ','.join(model[x].as_string() for x in P("X"))

if __name__ == '__main__':
    solver.run(prepare_data, get_result, sys.argv)
