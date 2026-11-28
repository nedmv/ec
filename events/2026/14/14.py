from math import inf

LIMIT=128

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def parse(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])
    borders = [[0 for _ in range(LIMIT)] for _ in range(LIMIT)]
    MOVES = (1, 0, -1, 0, 1)
    for row in range(rows):
        for col in range(cols):
            ch1 = ord(m[row][col])
            for i in range(4):
                r = row + MOVES[i]
                c = col + MOVES[i+1]
                ch2 = ord(' ')
                if 0 <= r < rows and 0 <= c < cols:
                    ch2 = ord(m[r][c])
                if ch1 != ch2:
                    borders[ch1][ch2] += 1
                    borders[ch2][ch1] += 1

    used = []
    for i, border in enumerate(borders):
        if sum(border) > 0:
            used.append(i)

    q = []
    for row in range(LIMIT):
        if row not in used:
            continue
        for col in range(row+1, LIMIT):
            cost = borders[row][col]
            if cost > 0:
                if row != ord(' ') and col != ord(' '):
                    cost //= 2
                q.append((cost, row, col))
    return q, used

def find(x, parent):
    if x == parent[x]:
        return x
    parent[x] = find(parent[x], parent)
    return parent[x]

def join(x, y, parent, size):
    x = find(x, parent)
    y = find(y, parent)
    if x == y:
        return False
    if size[y] > size[x]:
        x, y = y, x
    size[x] += size[y]
    parent[y] = x
    return True

def calc_join(q, parent, size):
    q.sort(reverse=True)
    res = 0
    while q:
        cost, x, y = q.pop()
        if join(x, y, parent, size):
            res += cost
    return res

def part1(D):
    MOVES = [1, 0, 1]
    m = parse_map(D)
    rows, cols = len(m), len(m[0])
    ans = (rows+cols) * 2
    for row in range(rows):
        for col in range(cols):
            for i in range(2):
                r = row + MOVES[i]
                c = col + MOVES[i+1]
                if 0 <= r < rows and 0 <= c < cols and m[row][col] != m[r][c]:
                    ans += 1
    return ans

def part2(D):
    q, _ = parse(D)
    parent = [i for i in range(LIMIT)]
    size = [1] * LIMIT
    return calc_join(q, parent, size)

def part3(D):
    pq, used = parse(D)
    ans = inf
    for a in used:
        for b in used:
            if a >= b or ord(' ') in (a, b):
                continue
            q = []
            parent = [i for i in range(LIMIT)]
            size = [1] * LIMIT
            for cost, x, y in pq:
                if x == a or x == b or y == a or y == b:
                    join(x, y, parent, size)
                else:
                    q.append((cost, x, y))
            ans = min(ans, calc_join(q, parent, size))
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)