import itertools
from pprint import pprint

import numpy as np

def parse(fname):
    board = []
    with open(fname) as f:
        board = [list(l.strip()) for l in f.readlines()]
    traces = [[] for _ in range(len(board))]
    for i in range(len(board)):
        for j in range(len(board[1])):
            if board[i][j] in "F7LJ-|":
                traces[i].append(True)
            else:
                traces[i].append(False)

    return board, traces

def p1():
    board, traces = parse('in.txt')
    while True:
        changed = False
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != ".":
                    continue
                up, down, left, right = False, False, False, False
                up_open, down_open, left_open, right_open = False,False,False,False
                if i > 0:
                    if board[i-1][j] in "F7|":
                        up = True
                        up_open = True
                    if board[i-1][j] == ".":
                        up_open = True
                if j < len(board[i]) - 1:
                    if board[i][j+1] in "-7J":
                        right = True
                        right_open = True
                    if board[i][j+1] == ".":
                        right_open = True
                if i < len(board) - 1:
                    if board[i+1][j] in "|LJ":
                        down = True
                        down_open = True
                    if board[i+1][j] == ".":
                        down_open = True
                if j > 0:
                    if board[i][j-1] in "-FL":
                        left = True
                        left_open = True
                    if board[i][j-1] == ".":
                        left_open = True

                if (down_open and right_open and not up_open and not left_open) or (down and right):
                    board[i][j] = "F"
                    changed = True
                if down_open and left_open and not up_open and not right_open or (down and left):
                    board[i][j] = "7"
                    changed = True
                if up_open and right_open and not left_open and not down_open or (up and right):
                    board[i][j] = "L"
                    changed = True
                if up_open and left_open and not down_open and not right_open or (up and left):
                    board[i][j] = "J"
                    changed = True
                if left_open and right_open and not up_open and not down_open or (left and right):
                    board[i][j] = "-"
                    changed = True
                if up_open and down_open and not left_open and not right_open or (up and down):
                    board[i][j] = "|"
                    changed = True
        if not changed:
            break

    bases = {"|": 2,
             "-": 3,
             "F": 5,
             "7": 7,
             "L": 11,
             "J": 13}
    cost = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] in bases:
                cost += (1 + i + 1000 * j) * bases[board[i][j]]

    print("\n".join([''.join(l) for l in board]))
    print(cost)

def main():
    p1()

if __name__ == '__main__':
    main()
