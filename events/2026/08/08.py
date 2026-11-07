def parse_map(data):
    m = [[ch for ch in data[i]] for i in range(len(data))]
    for row in range(len(m)):
        for col in range(len(m[0])):
            if m[row][col] == '.':
                m[row][col] = '#'
    return m

def process(m, row, col, dr, dc):
    energy = 0
    shadow = 0
    while row < len(m) and col < len(m[0]) and m[row][col] != '#':
        h = ord(m[row][col]) - ord('0')
        if h > shadow:
            energy += 1
            shadow = h
        row += dr
        col += dc
        shadow -= 1
    return (energy, 0)

def process_with_warriors(m, row, col, dr, dc):
    energy = 0
    warriors = 0
    shadow = 0
    while row < len(m) and col < len(m[0]) and m[row][col] != '#':
        h = ord(m[row][col]) - ord('0')
        if h <= 0:
            h += 1
        elif h > shadow:
            shadow = h
            h += 1
            energy += 1
            if h == 10:
                warriors += 1
                h = -2
        m[row][col] = chr(ord('0')+h)
        row += dr
        col += dc
        shadow -= 1
    return (energy, warriors)

def calc_round(m, process, t):
    rows, cols = len(m), len(m[0])
    energy, warriors = 0, 0

    def update():
        nonlocal energy, warriors, start, diff
        cur_energy, cur_warriors = process(m, start[0], start[1], diff[0], diff[1])
        energy += cur_energy
        warriors += cur_warriors

    match t % 6:
        case 0:
            start = (rows // 2, 0)
            diff = (1, 1)
            while start[0] > 0:
                update()
                start = (start[0]-1, start[1]+1)

            while True:
                update()
                start = (0, start[1]+2)
                if m[start[0]][start[1]] == '#':
                    break
        case 4:
            start = (rows // 2, 0)
            diff = (-1, 1)
            while start[0] != rows-1:
                update()
                start = (start[0]+1, start[1]+1)

            while True:
                update()
                start = (rows-1, start[1]+2)
                if m[start[0]][start[1]] == '#':
                    break
        case 1:
            start = (rows // 2, cols-1)
            diff = (1, -1)
            while start[0] > 0:
                update()
                start = (start[0]-1, start[1]-1)

            while True:
                update()
                start = (0, start[1]-2)
                if m[start[0]][start[1]] == '#':
                    break
        case 3:
            start = (rows // 2, cols-1)
            diff = (-1, -1)
            while start[0] != rows-1:
                update()
                start = (start[0]+1, start[1]-1)

            while True:
                update()
                start = (rows-1, start[1]-2)
                if m[start[0]][start[1]] == '#':
                    break
        case 5:
            diff = (0, 2)
            for row in range(rows):
                col = 0
                while m[row][col] == '#':
                    col += 1
                start = (row, col)
                update()
        case 2:
            diff = (0, -2)
            for row in range(rows):
                col = cols-1
                while m[row][col] == '#':
                    col -= 1
                start = (row, col)
                update()
    return energy, warriors

def part1(D):
    m = parse_map(D)
    return calc_round(m, process, 0)[0]

def part2(D):
    m = parse_map(D)
    energy = 0
    for t in range(6):
        cur_energy, _ = calc_round(m, process, t)
        energy += cur_energy
    return energy

def part3(D):
    m = parse_map(D)
    target = 100000
    ans = 0
    t = 0
    while target > 0:
        energy, warriors = calc_round(m, process_with_warriors, t)
        ans += energy
        target -= warriors
        t += 1
    return ans


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)