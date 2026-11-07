from collections import defaultdict
from copy import deepcopy

NULL = 'NULL'

def parse(D):
    d = defaultdict(list)
    for line in D:
        line = line.split(':')
        t = line[0]
        ingr = line[1].split(',')
        d[t] = ingr
    return d


def part1(D):
    d = parse(D)
    q = [NULL]
    seen = {NULL}
    while q:
        t = q.pop()
        for ingr in d[t]:
            if ingr not in seen:
                seen.add(ingr)
                q.append(ingr)
    return len(seen)-1


def part2(D):
    ans = 0
    d = parse(D)
    cd = deepcopy(d)
    for tar in cd:
        if tar == NULL:
            continue
        seen = set()
        seen.add(tar)
        q = [tar]
        while q:
            t = q.pop()
            if t == NULL:
                ans += 1
                break
            for ingr in d[t]:
                if ingr not in seen:
                    seen.add(ingr)
                    q.append(ingr)
    return ans


def part3(D):
    ans = 0
    NULLS = [f'NULLv{i}' for i in range(1, 4)]
    d = parse(D)
    cd = deepcopy(d)
    for tar in cd:
        if tar in NULLS:
            continue
        q = [tar]
        seen = {tar}
        picked = 0
        while q:
            t = q.pop()
            if t in NULLS:
                picked |= 1 << (NULLS.index(t))
                if picked not in [1, 2, 4]:
                    ans += 1
                    break
            for ingr in d[t]:
                if ingr not in seen:
                    seen.add(ingr)
                    q.append(ingr)
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)