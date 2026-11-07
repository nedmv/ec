def parse(D):
    energy = [0]
    connections = [[]]
    max_connections = 0
    start = 0
    for i, line in enumerate(D):
        line = line.split(", ")
        e = int(line[1].split('=')[1])
        conn = [int(x) for x in line[2].split('=')[1].split(',')]
        if len(conn) > max_connections:
            max_connections = len(conn)
            start = i
        energy.append(e)
        connections.append(conn)
    return energy, connections, start+1

def part1_2(D, **kwargs):
    energy, conn, start = parse(D)
    strength = kwargs['strength']
    q = [(strength, start)]
    while q:
        e, pos = q.pop()
        energy[pos] += e
        e -= 1
        if e == 0:
            continue
        for c in conn[pos]:
            q.append((e, c))
    return sum(energy)

def part3(D, **kwargs):
    energy, conn, _ = parse(D)
    limit = kwargs['limit']
    n = len(conn)

    max_e = 0
    for step in range(1, n):
        en = [energy[i] for i in range(len(energy))]
        exploded = [False]*n
        cur = [[0]*11 for _ in range(n)]
        cur[step][10] = 1

        stage = 0
        while sum([sum(x) for x in cur]) > 0:
            stage += 1
            #apply energy
            for i in range(1, n):
                if exploded[i]:
                    continue
                for e in range(1, 11):
                    en[i] += e * cur[i][e]

            #explode
            next = [[0]*11 for _ in range(n)]
            for i in range(1, n):
                if not exploded[i] and en[i] >= limit:
                    exploded[i] = True
                    for e in range(1, 11):
                        for c in conn[i]:
                            if not exploded[c]:
                                next[c][e-1] += cur[i][e]
                        cur[i][e] = 0
                    for c in conn[i]:
                        if not exploded[c]:
                            next[c][10] += 1

            #generate next impulses
            for i in range(1, n):
                if exploded[i]:
                    continue
                for c in conn[i]:
                    if exploded[c]:
                        continue
                    for e in range(1, 11):
                        next[c][e-1] += cur[i][e]
            #copy next to cur
            for i in range(1, n):
                if exploded[i]:
                    continue
                for e in range(1, 11):
                    cur[i][e] = next[i][e]

        cur_e = sum(en[i] for i in range(n) if not exploded[i])
        max_e = max(max_e, cur_e)
    return max_e


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1_2, part1_2, part3,
        example={"1": {"strength": 5}, "2": {"strength": 10}, "3": {"limit": 100}},
        input=  {"1": {"strength": 5}, "2": {"strength": 10}, "3": {"limit": 1000000}})