
def p1():
    locals = {'acc': 2026}
    with open('in.txt') as f:
        for l in f:
            l = l.strip()
            if 'if' in l:
                l += ' else acc'
            exec(l, locals=locals)
    print(locals['acc'])

def main():
    p1()

if __name__ == '__main__':
    main()
