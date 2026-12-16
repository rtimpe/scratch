import tqdm
from matplotlib import pyplot as plt
import numpy as np
import itertools

def load_data():
    lines = open('in.txt').readlines()
    pts = [list(map(int, l.split(','))) for l in lines]
    return np.asarray(pts)

def pt2():
    pts = load_data()
    print(pts)
    pts[:,0] -= pts[:,0].min()
    pts[:,1] -= pts[:,1].min()
    n = pts[:, 0].max()
    m = pts[:, 1].max()
    grid = np.zeros((n, m), dtype=bool)
    print(n*m)

    plt.scatter(pts[:,0], pts[:,1])
    plt.show()

if __name__ == '__main__':
    pt2()
