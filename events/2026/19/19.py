from collections import defaultdict
from itertools import permutations
from math import prod

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def parse_two_maps(data):
    split_pos = 0
    for i, line in enumerate(data):
        if not line:
            split_pos = i
            break
    a = parse_map(data[:split_pos])
    b = parse_map(data[split_pos+1:])
    return a, b

def get_color(x, y):
    if x == y:
        return x
    if 'K' in (x, y):
        return 'K'
    if x > y:
        x, y = y, x
    match (x, y):
        case ('C', 'M'):
            return 'B'
        case ('C', 'Y'):
            return 'G'
        case ('M', 'Y'):
            return 'R'
        case _:
            assert False

def calc(map_a, map_b):
    rows, cols = len(map_a), len(map_a[0])
    colors = defaultdict(int)
    for r in range(rows):
        for c in range(cols):
            colors[get_color(map_a[r][c], map_b[r][c])] += 1
    return prod(sorted(colors.values(), reverse=True)[:3])

def part1(D):
    a, b = parse_two_maps(D)
    return calc(a, b)

def part2(D):
    a, b = parse_two_maps(D)
    rows, cols = len(a), len(a[0])

    ans = 0
    for cmb in list(permutations(['C', 'M', 'Y', 'K'])):
        b_real = [[cmb[int(b[r][c])-1] for c in range(cols)] for r in range(rows)]
        ans = max(ans, calc(a, b_real))
    return ans

def part3(D):
    a = parse_map(D)
    rows, cols = len(a), len(a[0])

    colors = defaultdict(int)
    for r in range(rows):
        for c in range(cols):
            x = a[r][c]
            colors[x] += 1

    total = rows * cols
    black = colors['K']
    non_black = total - colors['K']

    cur = non_black // 2
    ans2 = cur * black * (cur + non_black % 2)

    cur = non_black // 3
    ans3 = 0
    match non_black % 3:
        case 2:
            ans3 = (cur+1)*(cur+1)*cur
        case 1:
            ans3 = (cur+1)*cur*cur
        case 0:
            ans3 = cur*cur*cur
    return max(ans2, ans3)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)