def step(buttons, states):
    new_states = set()
    for s in states:
        s = str(s)
        for b in buttons:
            if b == '[bksp]':
                if len(s) > 1:
                    new = s[:-1]
                else:
                    new = '0'
            elif b == '[oct]':
                new = str(oct(int(s)))[2:]
            elif len(b) == 3:
                n = b[1]
                if s == '0':
                    new = n
                else:
                    new = s + n
            elif b[1] == '*':
                new = str(int(s) * int(b[2]))
            elif b[1] == '/':
                new = str(int(s) // int(b[2]))
            elif b[2:4] == '->':
                new = s.replace(b[1], b[4])
            else:
                raise RuntimeError('help')
            if len(new) > 4:
                continue
            new_states.add(new)
    return new_states

def p1():
    with open('in.txt') as f:
        buttons = next(f).split()

    states = {'0'}
    for _ in range(3):
        new_states = step(buttons, states)
        states |= new_states
        print(states)
        print(sum(int(s) for s in states))

def p2():
    with open('in.txt') as f:
        buttons = next(f).split()

    states = {'0'}
    while True:
        new_states = step(buttons, states)
        if new_states <= states:
            break
        states |= new_states
        print(states)
    print(sum(int(s) for s in states))

def main():
    # p1()
    p2()

if __name__ == '__main__':
    main()
