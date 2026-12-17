with open('advent11_2026.txt', 'r') as file:
    advent = file.read().splitlines()

warmup = False

if warmup:
    advent = [
        'acc = acc + 48 if acc < 460',
        'acc = 1538 - acc',
        'acc = 2109 - acc if acc > 1055',
        'acc = acc + 513',
        'acc = acc + -8 if acc > 1554',
        'acc = 3937 - acc',
        'acc = 4773 - acc if acc > 2385',
        'acc = acc + 1 if acc > 2380',
        'acc = 4765 - acc if acc < 2382',
        'acc = acc + -1 if acc < 2384',
        'acc = 4769 - acc if acc < 2385',
        'acc = acc + -359'
    ]

acc = 2026
for line in advent:
    if '>' in line:
        if acc > int(line[line.index('>')+2:]):
            if '+' in line:
                acc += int(line[line.index('+')+2:line.index('i')-1])
            else:
                acc = int(line[6:line.index('i')-7]) - acc
    elif '<' in line:
        if acc < int(line[line.index('<')+2:]):
            if '+' in line:
                acc += int(line[line.index('+')+2:line.index('i')-1])
            else:
                acc = int(line[6:line.index('i')-7]) - acc
    else:
        if '+' in line:
            acc += int(line[line.index('+')+2:])
        else:
            acc = int(line[6:-6]) - acc

print(acc)


