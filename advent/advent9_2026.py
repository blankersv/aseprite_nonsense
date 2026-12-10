def vprint(list_of_chars):
    concat = ''
    for letter in list_of_chars:
        concat += letter
    print(concat)

with open('advent9_2026.txt', 'r') as file:
    advent = file.read().splitlines()

fantasy = False

if fantasy:
    advent = ['...#..',
              '......',
              'F...F.',
              'L..7..',
              '......',
              '...#..']
    advent = ['..........',
              '.|.F..|...',
              '..|....-..',
              '...L.F-..J',
              'L...#...-.',
              '.....-...|',
              '..7#L..|..',
              '|.........',
              '..||..-.-.',
              '..........']


for ll in range(len(advent)):
    advent[ll] = '#' + advent[ll] + '#'
advent = ['#' * len(advent[0])] + advent + ['#' * len(advent[0])]
advent = [list(advent[ll]) for ll in range(len(advent))]

possible_traces_dict = {}
for rr in range(1, len(advent) - 1):
    for cc in range(1, len(advent) - 1):
        if advent[rr][cc] == '.':
            possible_traces_dict[(rr, cc)] = set(['F', '7', 'L', 'J','-','|'])

num_changes = 1
while num_changes > 0:
    num_changes = 0
    for rr in range(1, len(advent) - 1):
        for cc in range(1, len(advent) - 1):
            if advent[rr][cc] == '.':
                # print('-' * 16)
                # print('r, c =', rr, cc)
                prechange = len(possible_traces_dict[(rr, cc)])
                if advent[rr-1][cc] in ['#', 'J', 'L', '-']: # above blocks
                    possible_traces_dict[(rr, cc)] -= set(['|', 'L', 'J'])
                    # print('above blocks')
                elif advent[rr-1][cc] in ['|', 'F', '7']: # above connects
                    possible_traces_dict[(rr, cc)] -= set(['-', 'F', '7'])
                    # print('above connects')
                if advent[rr+1][cc] in ['#', 'F', '7', '-']: # below blocks
                    possible_traces_dict[(rr, cc)] -= set(['|', 'F', '7'])
                    # print('below blocks')
                elif advent[rr+1][cc] in ['|', 'J', 'L']:  # below connects
                    possible_traces_dict[(rr, cc)] -= set(['-','J','L'])
                    # print('below connects')
                if advent[rr][cc-1] in ['#', 'J', '7', '|']: # leftward blocks
                    possible_traces_dict[(rr, cc)] -= set(['J','7','-'])
                    # print('leftward blocks')
                elif advent[rr][cc-1] in ['-','F','L']:  # leftward connects
                    possible_traces_dict[(rr, cc)] -= set(['|','F','L'])
                    # print('leftward connects')
                if advent[rr][cc+1] in ['#', 'L', 'F', '|']: # rightward blocks
                    possible_traces_dict[(rr, cc)] -= set(['F', 'L', '-'])
                    # print('rightward blocks')
                elif advent[rr][cc+1] in ['-','J','7']: # rightward connects
                    possible_traces_dict[(rr, cc)] -= set(['|','J','7'])
                    # print('rightward connects')
                if len(possible_traces_dict[(rr, cc)]) == 1:
                    advent[rr][cc] = list(possible_traces_dict[(rr, cc)])[0]
                    # print('changing r,c =', rr, cc, 'to', list(possible_traces_dict[(rr, cc)])[0])
                if prechange != len(possible_traces_dict[(rr, cc)]):
                    num_changes += 1

traces_costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}
total_cost = 0
for rr in range(1, len(advent) - 1):
    for cc in range(1, len(advent) - 1):
        total_cost += traces_costs[advent[rr][cc]] * (1 + rr - 1 + (cc - 1) * 1000)

print('total cost =', total_cost)

# for line in advent:
#     vprint(line)



