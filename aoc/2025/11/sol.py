import networkx
from collections import deque
from matplotlib import pyplot as plt

def explore(n, edges):
    if n == 'out':
        return 1

    s = 0
    for next_ in edges[n]:
        s += explore(next_, edges)

    return s

def pt1():
    edges = {}
    with open('in.txt') as f:
        for l in f:
            n = l.split(':')[0]
            ns = l.split(':')[1].split()
            edges[n] = ns

    ret = explore('you', edges)
    print(f'num paths:\n{ret}')

def path_lens(edges, start):
    d = deque([(start, 0)])
    s = {start}

    ret = {}
    while d:
        n, l = d.popleft()
        ret[n] = l
        if n == 'out':
            break
        for next_ in edges[n]:
            if next_ not in s:
                d.append((next_, l + 1))
                s.add(next_)
    return ret

def count_paths(edges, pls, start, end):
    d = deque([start])

    ret = 0
    while d:
        n = d.popleft()
        if pls[n] > pls[end]:
            continue
        if n == end:
            ret += 1
            continue
        for next_ in edges[n]:
            d.append(next_)
    return ret

def pt2():
    edges = {}
    G = networkx.DiGraph()
    with open('in.txt') as f:
        for l in f:
            n = l.split(':')[0]
            ns = l.split(':')[1].split()
            edges[n] = ns
            for o in ns:
                G.add_edge(n, o)
    colors = [('red' if n in ('dac', 'fft') else 'blue') for n in G]
    # G.remove_node('dac')
    # pos = networkx.bfs_layout(G, 'svr')
    # networkx.draw(G, pos=pos, node_color=colors, with_labels=True)
    # plt.show()

    pls = path_lens(edges, 'svr')
    svr_fft = count_paths(edges, pls, 'svr', 'fft')
    fft_dac = count_paths(edges, pls, 'fft', 'dac')
    dac_out = count_paths(edges, pls, 'dac', 'out')
    print(f'num paths:\n{svr_fft * fft_dac * dac_out}')

def main():
    pt2()

if __name__ == '__main__':
    main()
