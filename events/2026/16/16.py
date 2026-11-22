def part1(D):
    ans = 0
    l = [x for x in D[0]]
    start = 0
    while start < len(l):
        ch = l[start]
        pos = start
        while pos < len(l) and l[pos] == ch:
            pos += 1
        end = len(l) - 1 - l[::-1].index(ch)
        if end == pos-1:
            pass
        else:
            l[pos:end+1] = l[pos:end+1][::-1]
            ans += 1
        start = pos
    return ans


def solve23(D, **kwargs):
    n = kwargs['n']
    ans = 0
    line = [x for x in D[0]]*n

    start = 0
    for _ in range(3):
        l = start
        r = len(line)-1
        left = []
        right = []

        while l < r:
            while line[l] == line[start]:
                left.append(line[l])
                l += 1
            while line[r] != line[start]:
                right.append(line[r])
                r -= 1

            ans += (r-l+1)
            if l >= r:
                break

            while line[r] == line[start]:
                left.append(line[r])
                r -= 1
            while line[l] != line[start]:
                right.append(line[l])
                l += 1

            ans += (r-l+1)

        start = len(left)
        line = left + right[::-1]

    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, solve23, solve23,
        example = {"2": {"n": 10}, "3": {"n": 100}},
        input   = {"2": {"n": 10}, "3": {"n": 100}})