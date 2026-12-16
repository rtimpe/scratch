from collections import namedtuple

import numpy as np

absolute = namedtuple('absolute', ['name', 'pos'])
relative = namedtuple('relative', ['name', 'p', 'v'])
between = namedtuple('between', ['name', 'a', 'b'])

def parse(file_name):
    insts = []
    with open(file_name) as f:
        for l in f:
            if 'is at' in l:
                parts = l.split()
                loc = np.asarray([int(x) for x in parts[3].split(',')])
                insts.append(absolute(parts[0], loc))
            elif 'from' in l:
                parts = l.split()
                loc = np.asarray([int(x) for x in parts[2].split(',')])
                insts.append(relative(parts[0], parts[4], loc))
            elif 'is between' in l:
                parts = l.split()
                insts.append(between(parts[0], parts[3], parts[5]))
    return insts

def p1():
    insts = parse('in.txt')

    # find colinear relations
    for i, a in enumerate(insts):
        for b in insts:
            if isinstance(a, between) and isinstance(b, between):
                if ((a.name == b.a and a.b == b.name) or (b.name == a.a and b.b == a.name)):
                    print(a, b)
                if a.a == b.b or a.b == b.a:
                    print(a, b)

    locs = {}
    while True:
        placed = []
        for i in insts:
            if isinstance(i, absolute):
                if i.name not in locs:
                    locs[i.name] = i.pos
                    placed.append(i.name)
            elif isinstance(i, relative):
                if i.name not in locs and i.p in locs:
                    locs[i.name] = locs[i.p] + i.v
                    placed.append(i.name)
                if i.p not in locs and i.name in locs:
                    locs[i.p] = locs[i.name] - i.v
                    placed.append(i.p)
            else:
                if i.name not in locs and i.a in locs and i.b in locs:
                    v = locs[i.a] - locs[i.b]
                    v = v // 2
                    locs[i.name] = locs[i.b] + v
                    placed.append(i.name)
                if i.a not in locs and i.name in locs and i.b in locs:
                    v = locs[i.name] - locs[i.b]
                    locs[i.a] = locs[i.name] + v
                    placed.append(i.a)
                if i.b not in locs and i.name in locs and i.a in locs:
                    v = locs[i.name] - locs[i.a]
                    locs[i.b] = locs[i.name] + v
                    placed.append(i.b)
        if not placed:
            break
        print(len(placed))


    print(locs['SHOVEL'])
    # print(locs['JQ'])
    print(locs['TKVK'])

def main():
    p1()

if __name__ == '__main__':
    main()
