import functools
import operator

import numpy as np

def load_data():
    parts = open('in.txt').read().split('\n\n')
    shapes = [s[3:] for s in parts[:-1]]
    layouts = parts[-1].strip().split('\n')
    sizes = []
    counts = []
    for l in layouts:
        parts = l.split(':')
        sizes.append(list(map(int, parts[0].split('x'))))
        counts.append(list(map(int, parts[1].split())))
    return shapes, sizes, counts

def pt1():
    shapes, sizes, counts = load_data()
    shape_sizes = np.array([s.count('#') for s in shapes])
    can_fit = 0
    for sz, cnt in zip(sizes, counts):
        area = sz[0] * sz[1]
        min_area = np.sum(shape_sizes * cnt)
        tiles_in_area = (sz[0] // 3) * (sz[1] // 3)
        needed_tiles = np.sum(cnt)
        if needed_tiles > tiles_in_area and area >= min_area:
            print('undecided')
        if tiles_in_area >= needed_tiles:
            can_fit += 1
    print(f'can fit\n{can_fit}')

def main():
    pt1()

if __name__ == '__main__':
    main()
