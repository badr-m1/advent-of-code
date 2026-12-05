from math import sin, cos, radians


def read_file(filename):
    grid = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f.readlines():
            row = [True if x =="#" else False for x in line.strip()]
            grid.append(row)

    return grid


grid = read_file("input.txt")

def solve_p1(grid):
    squares = 0
    w = len(grid[0])
    h = len(grid)

    for x in range(w):
        for y in range(h):
            if grid[y][x]:
                n = min(h-y, w-x)
                for i in range(1, n):
                    if grid[y+i][x+i] and grid[y+i][x] and grid[y][x+i]:
                        squares += 1

    return squares

print(solve_p1(grid))

def rotate(a, b, angle):
    theta = radians(angle)

    x = b[0] - a[0]
    y = b[1] - a[1]

    return (
        a[0] + x * cos(theta) - y * sin(theta),
        a[1] + x * sin(theta) + y * cos(theta)
    )

def solve_p2(grid):
    squares = 0
    w = len(grid[0])
    h = len(grid)
    tree_locs = []

    for x in range(w):
        for y in range(h):
            if grid[y][x]:
                tree_locs.append((x,y))

    tree_locs = set(tree_locs)
    for loc1 in tree_locs:
        for loc2 in tree_locs:
            if loc1 == loc2: continue

            cx = (loc1[0] + loc2[0]) / 2
            cy = (loc1[1] + loc2[1]) / 2
            vx = loc2[0] - cx
            vy = loc2[1] - cy

            c1 = (cx + vx, cy + vy)
            c2 = (cx - vy, cy + vx)
            c3 = (cx - vx, cy - vy)
            c4 = (cx + vy, cy - vx)

            if c1 in tree_locs and c2 in tree_locs and c3 in tree_locs and c4 in tree_locs:
                squares += 1

    return squares//4

print(solve_p2(grid))