import itertools
import copy
from pprint import pprint

import numpy as np

def parse(fname):
    board = []
    with open(fname) as f:
        board = [list(l.strip()) for l in f.readlines()]
    return board

def get_cost(board):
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
    return cost


def p1():
    board = parse('in.txt')
    board = fill(board)

    # print_board(board)
    cost = get_cost(board)
    print(cost)
    return board

def print_board(board):
    print("\n".join([''.join(l) for l in board]))

def circuit_is_valid(board, start, full_len):
    start = np.asarray(start)
    n = len(board)
    m = len(board[0])

    stack = [(start, 1)]
    seen = set()
    up = np.asarray((-1, 0))
    down = np.asarray((1, 0))
    right = np.asarray((0, 1))
    left = np.asarray((0, -1))
    found_path = None
    while stack:
        cur, l = stack.pop()
        if all(cur == start) and l > 3:
            found_path = l - 1
            break
        if tuple(cur) in seen or cur[0] < 0 or cur[0] >= n or cur[1] < 0 or cur[1] >= m:
            continue

        seen.add(tuple(cur))
        symbol = board[cur[0]][cur[1]]
        if symbol == '|':
            stack.append((cur + up, l + 1))
            stack.append((cur + down, l + 1))
        if symbol == '-':
            stack.append((cur + left, l + 1))
            stack.append((cur + right, l + 1))
        if symbol == 'F':
            stack.append((cur + right, l + 1))
            stack.append((cur + down, l + 1))
        if symbol == 'J':
            stack.append((cur + up, l + 1))
            stack.append((cur + left, l + 1))
        if symbol == '7':
            stack.append((cur + left, l + 1))
            stack.append((cur + down, l + 1))
        if symbol == 'L':
            stack.append((cur + up, l + 1))
            stack.append((cur + right, l + 1))

    return found_path is None or found_path == full_len

# class InvalidBoard(Exception):
#     pass

def fill(board):
    changed = True
    while changed:
        changed = False
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] != ".":
                    continue
                guesses = get_valid_guesses(board, (i, j))
                # print(guesses)
                if len(guesses) == 1:
                    board[i][j] = guesses.pop()
                    changed = True
                # if placed_here and check_cb:
                #     if not check_cb(board, (i, j)):
                #         raise InvalidBoard()

    return board

def find_full_path_len(board):
    l = 0
    for row in board:
        for s in row:
            if s != '#':
                l += 1

    return l

symbol_dirs = {"up": set("|JL"),
               "down": set("|F7"),
               "left": set("-J7"),
               "right": set("-FL")}
reverse_dir = {"up": "down",
               "down": "up",
               "left": "right",
               "right": "left",}
def get_state(board, pos):
    assert board[pos[0]][pos[1]] == '.'

    state = {}
    n = len(board)
    m = len(board[0])

    for dir, v in (("up", (-1, 0)),
                   ("down", (1, 0)),
                   ("left", (0, -1)),
                   ("right", (0, 1))):
        ind = np.asarray(v) + pos
        if ind[0] < 0 or ind[0] >= n or ind[1] < 0 or ind[1] >= m:
            state[dir] = "blocked"
            continue
        val = board[ind[0]][ind[1]]
        if val in symbol_dirs[reverse_dir[dir]]:
            state[dir] = "forced"
        elif val == '.':
            state[dir] = "unknown"
        else:
            state[dir] = "blocked"
    return state

def get_valid_guesses(board, pos):
    assert board[pos[0]][pos[1]] == '.'

    guesses = set("-|F7JL")

    state = get_state(board, pos)
    for dir in ["up", "down", "left", 'right']:
        if state[dir] == 'forced':
            guesses &= symbol_dirs[dir]
        elif state[dir] == 'blocked':
            guesses -= symbol_dirs[dir]

    # if len(guesses) == 0:
    #     print('no guesses!!')
    #     print(pos)
    #     print_board(board)
    # assert len(guesses) > 0
    return guesses

def find_guesses(board):
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == '.':
                guesses = get_valid_guesses(board, (i, j))
                # assert len(guesses) > 1
                return (i, j), guesses
    assert False

def board_full(board):
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == '.':
                return False
    return True

def p2():
    board = parse('in.txt')
    board = fill(board)
    full_len = find_full_path_len(board)

    # print_board(board)
    # pos, guesses = find_guesses(board)
    # old_board = copy.deepcopy(board)
    # cur_guess = guesses.pop()
    # board[pos[0]][pos[1]] = cur_guess
    # all_guesses = [(old_board, pos, guesses)]

    # while True:
    #     fill(board)
    #     if not circuit_is_valid(board, pos, full_len):
    #         board, pos, guesses = all_guesses.pop()
    #         if guesses:
    #             old_board = copy.deepcopy(board)
    #             cur_guess = guesses.pop()
    #             board[pos[0]][pos[1]] = cur_guess
    #             all_guesses.append((old_board, pos, guesses))
    #             continue
    #         else:
    #             # board, pos, guesses = all_guesses.pop()
    #             continue
    #     if board_full(board):
    #         break

    # print_board(new_board)
    # print(circuit_is_valid(board, pos, full_len))
    board = explore(board, full_len)
    print_board(board)
    cost = get_cost(board)
    print(cost)


def explore(board, full_len):
    pos, guesses = find_guesses(board)
    print(f'{pos=}')
    for guess in guesses:
        local_board = copy.deepcopy(board)
        local_board[pos[0]][pos[1]] = guess
        fill(local_board)
        if not circuit_is_valid(local_board, pos, full_len):
            continue
        if board_full(local_board):
            return local_board
        ret = explore(local_board, full_len)
        if ret:
            return ret
    return False


def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
