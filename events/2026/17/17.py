from collections import deque
from math import inf

MOVES = (1, 0, -1, 0, 1)

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def part1(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])
    start = (0, 0)
    end = (rows-1, cols-1)

    q = deque([(0, start)])
    while q:
        cost, (row, col) = q.popleft()
        if (row, col) == end:
            return cost

        for i in range(4):
            r = row + MOVES[i]
            c = col + MOVES[i+1]
            if 0 <= r < rows and 0 <= c < cols and m[r][c] == '#':
                m[r][c] = '.'
                q.append((cost+1, (r, c)))

def solve23(D, part2):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])

    starts = [(0, 0, 1, 0), (0, 0, 0, 1)]
    end = (rows, cols)
    if part2:
        starts.pop()
        end = (0, 0)

    parent = {}
    good = set()
    for r in range(rows):
        for c in range(cols):
            if m[r][c] != '#':
                continue
            if r == 0 or m[r-1][c] == '.':
                good.add((r, c, r, c+1))
                parent[(r, c, r, c+1)] = (r, c)
            if r == rows-1 or m[r+1][c] == '.':
                good.add((r+1, c, r+1, c+1))
                parent[(r+1, c, r+1, c+1)] = (r, c)
            if c == 0 or m[r][c-1] == '.':
                good.add((r, c, r+1, c))
                parent[(r, c, r+1, c)] = (r, c)
            if c == cols-1 or m[r][c+1] == '.':
                good.add((r, c+1, r+1, c+1))
                parent[(r, c+1, r+1, c+1)] = (r, c)

    best = inf
    for start in starts:
        seen = {start}
        q = deque([(1, start)])
        while q:
            cost, (row1, col1, row2, col2) = q.popleft()
            if (row2, col2) == end:
                best = min(best, cost)
                break

            for i in range(4):
                r = row2 + MOVES[i]
                c = col2 + MOVES[i+1]
                if 0 <= r <= rows and 0 <= c <= cols:
                    next = (r, c, row2, col2)
                    if row2+col2 < r+c:
                        next = (row2, col2, r, c)

                    if next in seen or next not in good:
                        continue

                    (a, b) = parent[next]
                    (e, f) = parent[(min(row1, row2), min(col1, col2), max(row1, row2), max(col1, col2))]
                    if abs(a-e)+abs(b-f) > 1:
                        if a > e:
                            a, e = e, a
                        if b > f:
                            b, f = f, b
                        cnt = 0
                        for (x, y) in ((a, b), (e, f), (a, f), (e, b)):
                            if m[x][y] == '#':
                                cnt += 1
                        if cnt <= 2:
                            continue

                    seen.add(next)
                    q.append((cost+1, (row2, col2, r, c)))
    return best


def part2(D):
    return solve23(D, True)

def part3(D):
    return solve23(D, False)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)