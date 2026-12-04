
with open('advent2_2026.txt', 'r') as file:
    advent = file.read().splitlines()[0]

    real_shit = True

    offsets = {
        'r' : 0,
        'o' : 1,
        'y' : 2,
        'g' : 3,
        'b' : 4,
        'v' : 5
        }

    total = 0

    current_waypoint = 'r'

    part1 = False

    # Part 1
    if part1:
        if not real_shit:
            advent = 'obbvb'
            advent = 'roygbv'
            advent = 'vbgyor'
            advent = 'vvvvvv'

        for l in advent:
            step = ((offsets[l] - offsets[current_waypoint] - 1) % 6) + 1
            total += step
            current_waypoint = l

        print(total)

    # Part 2
    else:
        if not real_shit:
            advent = 'rybryb' # 32
            advent = 'vrvbvg' # 33
            advent = 'groovyyoyo' # 55
            advent = 'roygbvroygbvroygbv' # 103

        advent = ''.join(sorted(advent, key='rvbgyo'.index))

        for l in advent:
            step = ((offsets[l] - offsets[current_waypoint] - 1) % 6) + 1
            total += step
            current_waypoint = l

        print(total)





