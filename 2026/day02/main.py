def read_file(filename):
    program = ""
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f.readlines():
            program = line.strip()

    return program


program = read_file("input.txt")

def solve_p1(program):
    waypoints = { "r": [0, 6], "o": [1,7], "y":[2,8], "g":[3,9], "b": [4,10], "v": [5,11]}

    loc = 0
    steps = 0
    for inst in program:
        locs = waypoints[inst]
        if loc >= locs[0]:
            steps += locs[1] - loc
        else:
            steps += locs[0] - loc

        loc = locs[0]



    return steps

print(solve_p1(program))

from collections import Counter

def solve_p2(program):
    waypoints = "rvbgyo"
    n = len(waypoints)
    freq = Counter(program)
    steps = 0
    k = "r"

    while freq:
        steps += (freq.pop(k) - 1) * n
        idx = waypoints.index(k)

        for offset in range(1, n):
            next_k = waypoints[(idx + offset) % n]

            if next_k in freq:
                steps += n - offset
                k = next_k
                break

    return steps + n




print(solve_p2(program))