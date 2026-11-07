from collections import defaultdict

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

MOVES = (1, 0, -1, 0, 1) #SWNE
DIRS = ('v', '<', '^', '>')

def draw(m, ghosts):
    rows, cols = len(m), len(m[0])
    for r in range(rows):
        for c in range(cols):
            if m[r][c] != '#':
                m[r][c] = '.'
    for r, c, dir in ghosts:
        if m[r][c] == '.':
            m[r][c] = DIRS[dir]
        elif m[r][c] in DIRS:
            m[r][c] = '2'
        else:
            m[r][c] = chr(ord(m[r][c])+1)
    for row in range(rows):
        print(''.join(m[row]))

def find_ghosts(m):
    rows, cols = len(m), len(m[0])
    ghosts = []
    for r in range(rows):
        for c in range(cols):
            if m[r][c] in DIRS:
                ghosts.append((r, c, DIRS.index(m[r][c])))
    return ghosts


def part1(D):
    m = parse_map(D)
    ghosts = find_ghosts(m)
    collisions = 0

    for _ in range(10):
        next = defaultdict(list)
        for row, col, dir in ghosts:
            r = row + MOVES[dir]
            c = col + MOVES[dir+1]
            if m[r][c] == '#':
                collisions += 1
                next[(row, col)].append((dir+1) % 4)
            else:
                next[(r, c)].append(dir)
        ghosts = []
        for (row, col), dirs in next.items():
            if len(dirs) == 1:
                ghosts.append((row, col, dirs[0]))
            else:
                collisions += len(dirs)
                for dir in dirs:
                    dir = (dir+2) % 4
                    ghosts.append((row, col, dir))
    return collisions

def solve(D, **kwargs):
    m = parse_map(D)
    ghosts = find_ghosts(m)
    n = len(ghosts)
    collisions = kwargs['collisions']
    lifes = [collisions]*n
    t = 0
    seen = {tuple(ghosts) : (t, tuple(lifes))}

    def simulate():
        nonlocal t, lifes
        t += 1
        next = defaultdict(list)
        for i, (row, col, dir) in enumerate(ghosts):
            r = row + MOVES[dir]
            c = col + MOVES[dir+1]
            if m[r][c] == '#':
                lifes[i] -= 1
                if lifes[i] > 0:
                    ghosts[i] = (row, col, (dir+1) % 4)
                    next[(row, col)].append(i)
            else:
                ghosts[i] = (r, c, dir)
                next[(r, c)].append(i)
        for (row, col), ids in next.items():
            if len(ids) > 1:
                for i in ids:
                    dir = ghosts[i][2]
                    lifes[i] -= 1
                    if lifes[i] > 0:
                        ghosts[i] = (row, col, (dir+2) % 4)

    def check_dead():
        nonlocal n, t, seen, lifes, ghosts
        dead = {i for i in range(n) if lifes[i] == 0}
        if not dead:
            return
        seen = {}
        ghosts = [ghosts[i] for i in range(n) if i not in dead]
        lifes = [lifes[i] for i in range(n) if i not in dead]
        n -= len(dead)

    def check_cycle():
        nonlocal t, lifes, last_cycle
        ghost_tuple = tuple(ghosts)
        if ghost_tuple in seen:
            seen_t, seen_lifes = seen[ghost_tuple]
            diff = [seen_lifes[i] - lifes[i] for i in range(n)]
            min_cycles = min(lifes[i] // diff[i] for i in range(n))
            if len(ghosts) == 1: # last ghost may die before the end of detected cycle
                min_cycles -= 1
                last_cycle = True
            t += (t - seen_t) * min_cycles
            lifes = [lifes[i] - diff[i] * min_cycles for i in range(n)]
            check_dead()
        else:
            seen[ghost_tuple] = (t, tuple(lifes))

    last_cycle = False
    while n > 0:
        simulate()
        check_dead()
        if not last_cycle:
            check_cycle()
    return t

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, solve, solve,
        example={"2": {"collisions": 10}, "3": {"collisions": 1000000000000}},
            input={"2": {"collisions": 10000}, "3": {"collisions": 1000000000000}})