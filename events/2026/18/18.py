def parse(D):
    columns = []
    for line in D:
        vals = [int(k.split('=')[1]) for k in line.split()]
        if len(vals) == 2:
            vals.append(1)
        columns.append(vals)
    return columns

def solve(D):
    columns = parse(D)
    ans = 0
    q = []
    for x, y, width in columns:
        x0, y0 = (0, 0)
        while q and q[-1][1] <= y:
            x0, y0 = q.pop()
        if not q and y0 > 0:
            ans += y0 * (x-x0)
        q.append((x, y))
        if width > 1:
            q.append((x+width-1, y))

    if len(q) > 1:
        x, y = q.pop()
        while q:
            x0, y0 = q.pop()
            ans += y * (x-x0)
            x, y = x0, y0

    ans += max(columns, key=lambda x: x[1])[1]
    return ans


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(solve, solve, solve)