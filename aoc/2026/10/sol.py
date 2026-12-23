import collections

import numpy as np

def parse(fname):
    regions = []
    with open(fname) as f:
        r = []
        for l in f:
            l = l.strip()
            if len(l) == 0:
                regions.append(r)
                r = []
            else:
                r.append(l)
    regions.append(r)
    return regions

def shortest_path(map, start):
    n = len(map)
    m = len(map[0])
    q = collections.deque([(start, 0)])
    seen = set()

    while q:
        cur, l = q.popleft()
        if cur[0] < 0 or cur[0] >= n or cur[1] < 0 or cur[1] >= m:
            continue
        if map[cur[0]][cur[1]] == '#':
            continue

        if cur in seen:
            continue
        seen.add(cur)

        if map[cur[0]][cur[1]] == 'S':
            return l

        for d in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            q.append((tuple(np.asarray(d) + cur), l + 1))
    assert False

def check_region(region):
    l = 0
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == '@':
                l += shortest_path(region, (i, j))
    return l

def p1():
    regions = parse('in.txt')
    tot = 1
    for r in regions:
        l = check_region(r)
        tot *= l
    print(tot)

def main():
    p1()

if __name__ == '__main__':
    main()
