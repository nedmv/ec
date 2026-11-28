from math import lcm, inf

def process_with_loops(hands, dir, current, move):
    common = lcm(*hands)

    poses = []
    for i in range(3):
        pos = current[i] * (common // hands[i])
        poses.append(pos)

    d = {}
    ans = 0
    t = 0
    while t < max(move):
        if t in move:
            d.clear()

        tup = tuple(poses)
        if tup not in d:
            d[tup] = (t, ans)
        else:
            prev_t, prev_ans = d[tup]
            diff_t = t-prev_t
            diff_ans = ans-prev_ans
            d.clear()
            min_t = inf
            for i in range(3):
                if move[i] <= t:
                    continue
                min_t = min(min_t, move[i])
            loops = (min_t - t) // diff_t - 1
            if loops > 1:
                ans += loops * diff_ans
                t += loops * diff_t

        next = []
        seen = [set(), set(), set()]
        for i in range(3):
            if move[i] <= t:
                next.append(poses[i])
                seen[i] = {poses[i]}
                continue
            start = poses[i]
            finish = poses[i] + dir[i] * (common // hands[i])
            if finish < 0:
                finish += common
                start = common

            for val in range(start, finish+dir[i], dir[i]):
                seen[i].add(val)

            if common in seen[i]:
                seen[i].remove(common)
                seen[i].add(0)
            if finish == common:
                finish = 0

            next.append(finish)

        for i in range(3):
            for j in range(i+1, 3):
                moving_i = poses[i] != next[i]
                moving_j = poses[j] != next[j]
                if not moving_i and not moving_j: #not moving
                    continue
                if poses[i] == poses[j]: #starting together
                    continue
                if moving_i and moving_j and dir[i] == dir[j] and not seen[i].issubset(seen[j]) and not seen[j].issubset(seen[i]):
                            continue
                if seen[i] & seen[j]:
                    ans += 1
        poses = next
        t += 1

    return ans

def parse_clock(D, start):
    def split_hands(line):
        return line.split()[1].split(':')

    hands = [int(x) for x in split_hands(D[start])]
    dir = [1 if x == 'CW' else -1 for x in split_hands(D[start+1])]
    current = [int(x) for x in split_hands(D[start+2])]
    move = [int(x) for x in split_hands(D[start+3])]
    return hands, dir, current, move

def solve(D):
    ans = 0
    for i in range(0, len(D), 5):
        ans += process_with_loops(*parse_clock(D, i))
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts")
    from ec import run

    run(solve, solve, solve)