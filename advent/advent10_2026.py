import networkx as nx
from networkx.algorithms.shortest_paths.generic import shortest_path

with open('advent10_2026.txt', 'r') as file:
    advent = file.read().splitlines()

warmup = False

if warmup:
    advent = [
        '###################',
        '#@#...#@....#@....#',
        '#.#.#.#.###.#.#####',
        '#...#.#.#.#.#.#...#',
        '#.#####.#.#.#.#.#.#',
        '#....S#...#S#...#S#',
        '###################',
        '',
        '#########################',
        '#@..#.#@....#@..#.#@....#',
        '#.###.#.#####.#.#.#####.#',
        '#.....#.#...#.#.#.#.#...#',
        '#####.#.#.###.###.#.#.###',
        '#....S#....S#....S#....S#',
        '#########################',
        '',
        '#########################',
        '#@..#...#@....#.#@......#',
        '#.#.#.#.#.#####.#.#.#####',
        '#.#...#.#.#.....#.#.....#',
        '#.#######.#.###.#.#####.#',
        '#...#...#.#...#.#.#...#.#',
        '#.#.#.###.###.#.#.###.#.#',
        '#.#....S#.....#S#...#..S#',
        '#########################'
    ]

advents = [[] for ii in range(advent.count('') + 1)]

aa = 0
for line in advent:
    if line != '':
        advents[aa].append(line)
    else:
        aa += 1

mult_total = 1
for ad in advents:
    ad_total = 0
    at_poses = []
    s_poses = []

    graph = nx.Graph()
    for rr in range(1, len(ad)-1):
        for cc in range(1, len(ad[0])-1):
            if ad[rr][cc] != '#':
                if ad[rr][cc] == '@':
                    at_poses.append((rr, cc))
                if ad[rr][cc] == 'S':
                    s_poses.append((rr, cc))
                if ad[rr-1][cc] != '#':
                    graph.add_edge((rr, cc), (rr-1, cc))
                if ad[rr][cc-1] != '#':
                    graph.add_edge((rr, cc), (rr, cc-1))
                if ad[rr+1][cc] != '#':
                    graph.add_edge((rr, cc), (rr+1, cc))
                if ad[rr][cc+1] != '#':
                    graph.add_edge((rr, cc), (rr, cc+1))
    for atat in range(len(at_poses)):
        ad_total += len(nx.shortest_path(graph, source=at_poses[atat], target=s_poses[atat]))-1
    mult_total *= ad_total

print(mult_total)




# # Part 1
# print('Part 1:')
# for ID in edge_dict:
#     match = 0
#     for corner in corners:
#         if len(nx.shortest_path(edge_graph, source=ID, target=corner)) == int(len(edge_dict)**0.5):
#             match += 1
#     if match == 4:
#         print('center ID =', ID)
#






