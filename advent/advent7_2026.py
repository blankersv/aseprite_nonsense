def get_pos(line):
    return int(line[line.index('t')+2:line.index(',')]) , int(line[line.index(',')+1:])

def get_loc(line):
    return line[:line.index(' ')]

def get_changes(line):
    return int(line[line.index('s') + 2:line.index(',')]), int(line[line.index(',')+1:line.index('f')-1])

def get_endpoints(line):
    return line[line.index('n')+2:line.index('a')-1], line[line.index('d')+2:]

with open('advent7_2026.txt', 'r') as file:
    advent = file.read().splitlines()

practice = True

if practice:
    advent = [
        'A is at 10606,13707',
        'B is +17,-161 from A',
        'C is -91,+60 from D',
        'E is at 10379,13888',
        'G is +0,-0 from H',
        'SHOVEL is between F and C',
        'F is at 9960,13817',
        'D is between E and B',
    ]

# Part 1
found_coords = {}
while 'SHOVEL' not in found_coords:
    for line in advent:
        if get_loc(line) not in found_coords:
            if 'at' in line:
                found_coords[get_loc(line)] = (get_pos(line))
            elif 'from' in line:
                if line[line.index('m')+2:] in found_coords:
                    found_coords[get_loc(line)] = (found_coords[line[line.index('m')+2:]][0] + get_changes(line)[0],
                                                   found_coords[line[line.index('m')+2:]][1] + get_changes(line)[1])
            elif 'between' in line:
                end1, end2 = get_endpoints(line)
                if end1 in found_coords and end2 in found_coords:
                    found_coords[get_loc(line)] = [(found_coords[end1][0] + found_coords[end2][0]) // 2,
                                                   (found_coords[end1][1] + found_coords[end2][1]) // 2]
print('SHOVEL at', found_coords['SHOVEL'])

# Part 2
# The above process doesn't work switching 'SHOVEL' for 'X', just infinitely loops, since 'X' could be on the right-hand
# side of some equation. Instead, we should make a matrix equation, using only the locations that we need to in order to
# solve for 'X', and then solve that
need_to_include = set('X')
have_included = set()
unchanged = True

while unchanged:
    for line in advent:
        for need in need_to_include:
            if need in line:
                if 'at' in line:
                    pass
                elif 'from' in line:
                    pass
                elif 'between' in line:
                    pass






