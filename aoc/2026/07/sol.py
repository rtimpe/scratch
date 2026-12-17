from collections import namedtuple
import itertools

from z3 import *
import networkx as nx
import matplotlib
import matplotlib.pyplot as plt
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
    insts = parse('test.txt')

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
    return locs

def p2():
    insts = parse('in.txt')

    G = nx.Graph()
    for i in insts:
        if isinstance(i, absolute):
            G.add_node(i.name)
        if isinstance(i, relative):
            G.add_node(i.name)
            G.add_node(i.p)
            G.add_edge(i.name, i.p)
        if isinstance(i, between):
            G.add_node(i.name)
            G.add_node(i.a)
            G.add_node(i.b)
            G.add_edge(i.name, i.a)
            G.add_edge(i.name, i.b)

    s = Solver()
    for ind, i in enumerate(insts):
        if isinstance(i, absolute):
            x = RealVector(i.name, 2)
            s.add(x[0] == i.pos[0])
            s.add(x[1] == i.pos[1])
        if isinstance(i, relative):
            x = RealVector(i.name, 2)
            y = RealVector(i.p, 2)
            s.add(y[0] + i.v[0] == x[0])
            s.add(y[1] + i.v[1] == x[1])
        if isinstance(i, between):
            a = RealVector(i.a, 2)
            b = RealVector(i.name, 2)
            c = RealVector(i.b, 2)
            s.add(2 * b[0] - a[0] - c[0] == 0)
            s.add(2 * b[1] - a[1] - c[1] == 0)
    s.check()
    m = s.model()
    for d in m.decls():
        if d.name().startswith("X_") or d.name().startswith("JQ_") or d.name().startswith("TKVK_"):
            print ("%s = %s" % (d.name(), m[d]))

def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
