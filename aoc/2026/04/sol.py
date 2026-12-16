import itertools
import glob
import re
import math

def match_line(l):
    rb = 'roygbv'
    for n in range(1, len(l) + 1):
        for s in itertools.product(rb, repeat=n):
            extended = ''.join(s) * math.ceil(len(l) / n)
            if re.match(glob.translate(l), extended[:len(l)]):
                return n

def p1():
    s = 0
    with open('in.txt') as f:
        for l in f:
            l = l.strip()
            print(l)
            s += match_line(l)
    print(s)

def p2():
    with open('in.txt') as f:
        s = ''.join(l.strip() for l in f)
    n = len(s)
    for l in range(1, n):
        print(f'trying {l=}')
        cand = list(s[:l])
        for i in range(l+1, n):
            c_l = cand[i % l]
            s_l = s[i]
            print(f'{"".join(cand)=} {c_l=} {s_l=}')
            if s_l == '?':
                continue
            elif c_l == '?':
                print('update cand')
                cand[i % l] = s_l
            elif s_l != c_l:
                print('reject')
                break
        else:
            print(l)
            break

def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
