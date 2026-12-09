def vprint(list_of_chars):
    concat = ''
    for letter in list_of_chars:
        concat += letter
    print(concat)

with open('advent9_2026.txt', 'r') as file:
    advent = file.read().splitlines()

fantasy = True

if fantasy:
    advent = ['...#..',
              '......',
              'F...F.',
              'L..7..',
              '......',
              '...#..']

advent = [list(advent[ll]) for ll in range(len(advent))]

for (rr, cc), trace in zip([(0, 0), (0, -1), (-1, 0), (-1, -1)], ['F', '7', 'L', 'J']):
    if advent[rr][cc] != '#':
        advent[rr][cc] = trace


for line in advent:
    vprint(line)

for rr in range(len(advent)):
    if advent[rr][0] == '#':
        pass









