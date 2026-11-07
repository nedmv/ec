from collections import defaultdict

def solve_for_elements(D):
    ans = 0
    for line in D:
        _, growth, limit = (int(x.split('=')[1]) for x in line.split(', '))
        cur = [0]*(growth+1)
        cur[0] = 1
        total = 0
        t = 0
        half = growth // 2
        while total < limit:
            t += 1
            for i in reversed(range(growth)):
                cur[i+1] = cur[i]
                total += cur[i]
            cur[half] += 2 * cur[growth]
            cur[1] += cur[growth]
            total += cur[growth]
            cur[0] = 0
            cur[growth] = 0
        ans += t
    return ans

def solve_for_leaves(D):
    ans = 0
    for line in D:
        _, growth, limit = (int(x.split('=')[1]) for x in line.split(', '))
        cur = defaultdict(int)
        cur[0] = 1
        total = 1
        t = 0
        half = growth // 2
        while total < limit:
            diff = growth - max(cur.keys())
            t += diff
            next = defaultdict(int)
            for key, val in cur.items():
                next[key+diff] = val
            next[half] += 2 * next[growth]
            next[1] += next[growth]
            total += next[growth]
            next.pop(growth)
            cur = next
        if t == 0: # support case with limit == 1
            t = 1
        ans += t
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(solve_for_elements, solve_for_leaves, solve_for_leaves)