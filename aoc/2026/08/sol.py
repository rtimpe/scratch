import math

def parse(filename):
    with open(filename) as f:
        l1, l2, l3 = f.readlines()
        seed = l1.split()[-1]
        start = int(l2.split()[-1]) - 1
        l = int(l3.split()[-1])
    return seed, start, l

def p1():
    seed, start, l = parse('in.txt')

    s = seed
    i = 0
    while len(s) < start + l:
        sub = s[i:i+i+1]
        s += sub[::-1]
        print(s, i)
        i += 1
    password = s[start:start+l]
    print(password)

def loc_from_pos(pos, l_seed):
    c = -2 * (1 + pos - l_seed)
    assert c <= 0
    n = math.ceil((math.sqrt(1 - 4 * c) - 1) / 2)
    suf_start = (n * (n-1)) // 2 + l_seed
    suf_ind = pos - suf_start
    ind = 2 * (n - 1) - suf_ind
    return ind

def p2():
    seed, start, l = parse('in.txt')
    start += 100000000000000
    pw = ''
    for i in range(start, start+l):
        while i >= len(seed):
            i = loc_from_pos(i, len(seed))
        pw += seed[i]
    print(pw)

def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
