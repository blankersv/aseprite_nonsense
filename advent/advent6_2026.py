import networkx as nx

with open('advent6_2026.txt', 'r') as file:
    advent = file.read().splitlines()

coords_dict = {
    '1': [47, 30],
    '2': [29, 59],
    '3': [56, 35],
    #'2026': [x, y]
}
target = '2026'

frfr = False

if not frfr:
    advent = [
        '7-8',
        '6-9,8',
        '1-4,6',
        '5-7,6,2',
        '9-2,4',
        '3-1',
        '8-3'
    ]
    coords_dict = {
        '1': [11, 20],
        '2': [10, 22],
        '3': [12, 20],
        #'7': [12, 22]
    }
    target = '7'

edge_dict = {}
for wire in advent:
    left = wire[:wire.index('-')]
    rights = wire[wire.index('-')+1:].split(',')
    if left not in edge_dict:
        edge_dict[left] = set()
    for right in rights:
        edge_dict[left].add(right)
        if right not in edge_dict:
            edge_dict[right] = set()
        edge_dict[right].add(left)

corners = [ID for ID in edge_dict if len(edge_dict[ID]) == 2]
edge_graph = nx.Graph()
for ID in edge_dict:
    for other_ID in edge_dict[ID]:
        edge_graph.add_edge(ID, other_ID)

# Part 1
print('Part 1:')
for ID in edge_dict:
    match = 0
    for corner in corners:
        if len(nx.shortest_path(edge_graph, source=ID, target=corner)) == int(len(edge_dict)**0.5):
            match += 1
    if match == 4:
        print('center ID =', ID)

# Part 2
print('-' * 16, '\nPart 2:')

# the stuff below doesn't work because triangulation doesn't work in taxicab geometry

distances = [len(nx.shortest_path(edge_graph, source=str(ii), target=target)) - 1 for ii in range(1,4)]
possibles1 = set([(coords_dict['1'][0] + x, coords_dict['1'][1] + distances[0] - x) for x in range(distances[0] + 1)] +
              [(coords_dict['1'][0] - x, coords_dict['1'][1] + distances[0] - x) for x in range(distances[0] + 1)] +
              [(coords_dict['1'][0] + x, coords_dict['1'][1] + x - distances[0]) for x in range(distances[0] + 1)] +
              [(coords_dict['1'][0] - x, coords_dict['1'][1] + x - distances[0]) for x in range(distances[0] + 1)])
possibles2 = set([(coords_dict['2'][0] + x, coords_dict['2'][1] + distances[1] - x) for x in range(distances[1] + 1)] +
              [(coords_dict['2'][0] - x, coords_dict['2'][1] + distances[1] - x) for x in range(distances[1] + 1)] +
              [(coords_dict['2'][0] + x, coords_dict['2'][1] + x - distances[1]) for x in range(distances[1] + 1)] +
              [(coords_dict['2'][0] - x, coords_dict['2'][1] + x - distances[1]) for x in range(distances[1] + 1)])
possibles3 = set([(coords_dict['3'][0] + x, coords_dict['3'][1] + distances[2] - x) for x in range(distances[2] + 1)] +
              [(coords_dict['3'][0] - x, coords_dict['3'][1] + distances[2] - x) for x in range(distances[2] + 1)] +
              [(coords_dict['3'][0] + x, coords_dict['3'][1] + x - distances[2]) for x in range(distances[2] + 1)] +
              [(coords_dict['3'][0] - x, coords_dict['3'][1] + x - distances[2]) for x in range(distances[2] + 1)])

print('distances =', distances)

# print(possibles1)
# print(possibles2)
# print(possibles3)

for possibility in possibles1.intersection(possibles2, possibles3):
    print(possibility)