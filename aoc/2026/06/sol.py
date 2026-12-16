import collections
import math
import itertools
import numpy as np
import matplotlib.pyplot as plt

def bfs(p, adj, d):
    deq = collections.deque([(p, 0)])

    found = set()
    seen = set()
    while deq:
        cur, dist = deq.popleft()
        if cur in seen:
            continue
        seen.add(cur)
        if d is not None:
            if dist == d:
                found.add(int(cur))
            elif dist > d:
                break
        # print(f'at {cur}')
        for neighbor in adj[cur].nonzero()[0]:
            deq.append((neighbor, dist + 1))
            # print(f'add {neighbor}')
    return found

def parse():
    edges = []
    nodes = set()
    with open('in.txt') as f:
        for l in f:
            start, rest = l.split('-')
            start = int(start)
            others = [int(o) for o in rest.split(',')]
            edges.append((start, others))
            nodes.add(start)
            nodes |= set(others)
    n = max(nodes) + 1
    adj = np.full((n, n), False)
    for start, others in edges:
        for o in others:
            adj[start][o] = True
            adj[o][start] = True
    return nodes, adj

def p1():
    nodes, adj = parse()

    corners = []
    for i, l in enumerate(adj):
        neigh = np.sum(l)
        if neigh == 2:
            corners.append(i)

    side = int(np.sqrt(len(nodes)))
    cands = set(nodes)
    for c in corners:
        cands &= bfs(c, adj, side - 1)
    return cands.pop()

def neigh(adj, x):
    return set(adj[x].nonzero()[0])

def corner_fill(grid, adj, dist, dir1, dir2):
    n = len(grid)
    center = np.asarray((n // 2, n // 2))
    c1 = center + dist * dir1 + (dist - 1) * dir2
    c2 = center + (dist - 1) * dir1 + dist * dir2
    diag = center + (dist - 1) * dir1 + (dist - 1) * dir2
    corner = ((neigh(adj, grid[*c1]) & neigh(adj, grid[*c2])) - {grid[*diag]}).pop()
    corner_coord = center + dist * dir1 + dist * dir2
    grid[*corner_coord] = corner

def corner_fill2(grid, adj, pos, d1, d2):
    c1 = pos - d1
    c2 = pos - d2
    diag = pos - d1 - d2
    corner = (neigh(adj, grid[*c1]) & neigh(adj, grid[*c2]) - {grid[*diag]}).pop()
    grid[*pos] = corner

def is_valid(grid, coords):
    p1 = np.stack(np.where(grid == 1)).squeeze()
    p2 = np.stack(np.where(grid == 2)).squeeze()
    p3 = np.stack(np.where(grid == 3)).squeeze()
    v_1_2 = coords[2] - coords[1]
    print(f'{p1=} {p2=} {p3=}')
    try:
        if grid[tuple(p1 + v_1_2)] != 2:
            return False
    except IndexError:
        return False
    v_1_3 = coords[3] - coords[1]
    try:
        if grid[tuple(p1 + v_1_3)] != 3:
            return False
    except IndexError:
        return False
    v_2_3 = coords[3] - coords[2]
    try:
        if grid[tuple(p2 + v_2_3)] != 3:
            return False
    except IndexError:
        return False

    return True

def p2():
    target = 2026
    coords = {1: np.asarray([47,30]),
              2: np.asarray([29,59]),
              3: np.asarray([56,35]),
              }

    nodes, adj = parse()
    center = p1()
    n = int(np.sqrt(len(nodes)))
    grid = np.zeros((n, n), dtype=np.int64) - 1
    grid[n // 2, n // 2] = center

    # set first four, starting with up
    neighbors = adj[center].nonzero()[0]
    grid[n // 2 - 1][n // 2] = neighbors[0]
    lr = [(0, 1), (0, -1)]
    for o in neighbors[1:]:
        intersect = len(neigh(adj, o) & neigh(adj, neighbors[0]))
        if intersect == 1:
            grid[n // 2 + 1, n // 2] = o
        else:
            d = lr.pop()
            grid[n // 2 + d[0], n // 2 + d[1]] = o

    dirs = [np.asarray(x) for x in ((-1, 0), (0, 1), (1, 0), (0, -1), (-1, 0))]

    for dist in range(1, (n // 2) + 1):
        for d1, d2 in itertools.pairwise(dirs):
            cross(adj, grid, dist, d1, d2)
        if dist > 1:
            for d1, d2 in itertools.pairwise(dirs):
                corner_fill2(grid, adj, np.asarray([n // 2, n // 2]) + d1 * (dist - 1) + d2 * dist, d1, d2)
                corner_fill2(grid, adj, np.asarray([n // 2, n // 2]) + d1 * dist + d2 * (dist - 1), d1, d2)
        for d1, d2 in itertools.pairwise(dirs):
            corner_fill(grid, adj, dist, d1, d2)
    # print(grid[18:23, 18:23])
    # print(grid[10:25, 10:25])

    for _ in range(3):
        print(is_valid(grid, coords))
        print(is_valid(grid.T, coords))
        for a in range(2):
            temp_grid = np.flip(grid, a)
            res = is_valid(temp_grid, coords)
            if res:
                p_t = np.stack(np.where(temp_grid == target)).squeeze()
                p_1 = np.stack(np.where(temp_grid == 1)).squeeze()
                v = p_t - p_1
                print(coords[1] + v)

        grid = np.rot90(grid)

def cross(adj, grid, dist, dir1, dir2):
    n = len(grid)
    center = np.asarray((n // 2, n // 2))
    placed = set(x.item() for x in np.nditer(grid))
    for d in range(-(dist - 1), dist):
        p = center + dist * dir1 + d * dir2
        new = neigh(adj, grid[*(p - dir1)]) - placed
        if len(new) == 1:
            new = new.pop()
            grid[*p] = new
            # placed.add(new)

# def all_paths_bfs(start, adj):
#     deq = collections.deque([(start, 0)])

#     dists = {}
#     while deq:
#         cur, dist = deq.popleft()
#         if cur in dists:
#             continue
#         dists[cur] = dist
#         # print(f'at {cur}')
#         for neighbor in adj[cur].nonzero()[0]:
#             deq.append((neighbor, dist + 1))
#             # print(f'add {neighbor}')
#     return dists

# def coords_at_dist(start, dist):
#     ret = set()
#     for i in range(math.ceil(dist / 2)):
#         j = dist - i
#         ret.add(tuple((start + [i, j]).tolist()))
#         ret.add(tuple((start + [-i, j]).tolist()))
#         ret.add(tuple((start + [i, -j]).tolist()))
#         ret.add(tuple((start + [-i, -j]).tolist()))
#         ret.add(tuple((start + [j, i]).tolist()))
#         ret.add(tuple((start + [j, -i]).tolist()))
#         ret.add(tuple((start + [-j, i]).tolist()))
#         ret.add(tuple((start + [-j, -i]).tolist()))
#     return ret

# def p2():
#     nodes, adj = parse()
#     # target = 7
#     # coords = {1: np.asarray([11, 20]),
#     #           2: np.asarray([10, 22]),
#     #           3: np.asarray([12, 20]),
#     #           }
#     # corners = []
#     # for i, l in enumerate(adj):
#     #     neigh = np.sum(l)
#     #     if neigh == 2:
#     #         corners.append(i)

#     target = 2026
#     coords = {1: np.asarray([47,30]),
#               2: np.asarray([29,59]),
#               3: np.asarray([56,35]),
#               }

#     d_1 = all_paths_bfs(1, adj)[target]
#     d_2 = all_paths_bfs(2, adj)[target]
#     d_3 = all_paths_bfs(3, adj)[target]
#     print(f'{d_1=} {d_2=} {d_3=}')

#     c1 = coords_at_dist(coords[1], d_1)
#     c2 = coords_at_dist(coords[2], d_2)
#     c3 = coords_at_dist(coords[3], d_3)
#     img = np.zeros((200, 200))
#     for coord in itertools.chain(c1, c2, c3):
#         img[coord] = 1

#     plt.imshow(img)
#     plt.show()
#     print(f'{len(c1 & c2)}')
#     print(f'{len(c2 & c3)}')
#     print(f'{len(c1 & c3)}')
#     print(c1 & c2 & c3)

def main():
    # print(p1())
    p2()

if __name__ == '__main__':
    main()
