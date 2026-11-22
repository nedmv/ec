CHARS = '0123456789A+-= '
SEGMENTS = (6, 2, 5, 5, 4, 5, 6, 3, 7, 6, 6, 2, 1, 2, 0)
PLUS = [[8], [7], [], [9], [], [6, 9], [8], [], [], [8], [8], [], [11], [], []]
ZERO = [[10, 9, 6], [], [3], [2, 5], [], [3], [0, 10, 9], [], [], [0, 10, 6], [0, 9, 6], [], [], [], []]
MINUS = [[], [], [], [], [], [], [5], [1], [0, 10, 9, 6], [3, 5], [], [12], [], [], []]

def base11(num):
    if num == 0:
        return '0'
    rem = num % 11
    ch = 'A'
    if rem != 10:
        ch = chr(ord('0')+rem)
    return base11(num // 11).lstrip('0') + ch

def get_num(a):
    cur = 0
    for ch in a:
        cur *= 11
        cur += CHARS.index(ch)
    return cur

def apply_op(a, b, op):
    mul = 1 if op == '+' else -1
    return get_num(a) + mul * get_num(b)

def is_correct(line):
    ab, cd = line.split(' = ')
    a, op1, b = ab.split()
    c, op2, d = cd.split()
    return apply_op(a, b, op1) == apply_op(c, d, op2)

def calc_segments(line, predicate):
    if predicate(line):
        return sum(SEGMENTS[CHARS.index(ch)] for ch in line)
    return 0

def part1(D):
    return sum(calc_segments(line, is_correct) for line in D)

def part2(D):
    return base11(sum(calc_segments(line, is_correct) for line in D))

def part3(D):
    def backtrack(ids, pos, plus_done, minus_done):
        if pos >= len(ids) or (plus_done and minus_done):
            if plus_done ^ minus_done:
                return False
            line = ''.join(CHARS[id] for id in ids)
            ab, cd = line.split('=')
            a, op1, b = ab.split()
            c, op2, d = cd.split()
            return apply_op(a, b, op1) == apply_op(c, d, op2)
        if backtrack(ids, pos+1, plus_done, minus_done):
            return True
        id = ids[pos]
        if not plus_done and not minus_done and len(ZERO[id]) > 0:
            for nxt in ZERO[id]:
                ids[pos] = nxt
                if backtrack(ids, pos+1, True, True):
                    return True
                ids[pos] = id
        if not plus_done and len(PLUS[id]) > 0:
            for nxt in PLUS[id]:
                ids[pos] = nxt
                if backtrack(ids, pos+1, True, minus_done):
                    return True
                ids[pos] = id
        if not minus_done and len(MINUS[id]) > 0:
            for nxt in MINUS[id]:
                ids[pos] = nxt
                if backtrack(ids, pos+1, plus_done, True):
                    return True
                ids[pos] = id
        return False

    def can_be_fixed(line):
        return backtrack([CHARS.index(ch) for ch in line], 0, False, False)

    return base11(sum(calc_segments(line, can_be_fixed) for line in D))

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(part1, part2, part3)