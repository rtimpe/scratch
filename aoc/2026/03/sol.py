import itertools

def parse():
    a = []
    pos = []
    with open('in.txt') as f:
        for row, l in enumerate(f):
            b = []
            for col, c in enumerate(l):
                if c == '#':
                    b.append(True)
                    pos.append((row, col))
                elif c == '.':
                    b.append(False)
            a.append(b)
    n = len(a)
    return a, pos, n

def p2():
    grid, pos, n = parse()
    c = 0
    seen = set()
    for a, b in itertools.product(pos, pos):
        if a == b:
            continue
        rise = b[0] - a[0]
        run = b[1] - a[1]

        new = list(b)
        pts = {a, b}
        for d1, d2 in ((-run, rise), (-rise, -run)):
            new[0] += d1
            new[1] += d2
            if (0 <= new[0] < n) and (0 <= new[1] < n) and grid[new[0]][new[1]]:
                pts.add(tuple(new))
        if len(pts) == 4:
            seen.add(frozenset(pts))
    print(len(seen))

def p1():
    a, _, n = parse()
    c = 0
    for i in range(n):
        for j in range(n):
            for l in range(1, n - max(i, j)):
                if a[i][j] and a[i+l][j] and a[i][j+l] and a[i+l][j+l]:
                    c += 1

    print(c)

def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
