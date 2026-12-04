

with open('advent3_2026.txt', 'r') as file:
    advent = file.read().splitlines() # 141 x 141

    lets_go = True

    part1 = False
    if part1:
        if not lets_go:
            advent = ['.##..',
                      '.##.#',
                      '.....',
                      '#.##.',
                      '..##.'] # 2
            advent = ['#.#.#',
                      '.....',
                      '#.#.#',
                      '.....',
                      '#.#.#'] # 5
            advent = ['#####',
                      '#####',
                      '#####',
                      '#####',
                      '#####'] # 30

        tree_positions = []
        for ii in range(len(advent)):
            for jj in range(len(advent[0])):
                if advent[ii][jj] == '#':
                    tree_positions.append([ii, jj])

        print(tree_positions)

        num_squares = 0

        for tt in range(len(tree_positions)):
            row, col = tree_positions[tt][0], tree_positions[tt][1]
            right_partners_top = [tree for tree in tree_positions[tt + 1:] if tree[0] == row]
            down_partners_left = [tree for tree in tree_positions[tt + 1:] if tree[1] == col]
            for rr in range(len(right_partners_top)):
                partner_col = right_partners_top[rr][1]
                for dd in range(len(down_partners_left)):
                    partner_row = down_partners_left[dd][0]
                    if row - partner_row == col - partner_col:
                        if [partner_row, partner_col] in tree_positions:
                            num_squares += 1

    else:
        if not lets_go:
            advent = ['#.###',
                      '.##.#',
                      '##.##',
                      '.#.#.',
                      '.##.#']  # 5
            advent = ['#######',
                      '#######',
                      '#######',
                      '#######',
                      '#######',
                      '#######',
                      '#######'] # 196

        tree_positions = []
        for ii in range(len(advent)):
            for jj in range(len(advent[0])):
                if advent[ii][jj] == '#':
                    tree_positions.append([ii, jj])

        num_squares = 0

        for tt in range(len(tree_positions)):
            row, col = tree_positions[tt][0], tree_positions[tt][1]
            for pp in range(tt+1, len(tree_positions)):
                partner_row, partner_col = tree_positions[pp][0], tree_positions[pp][1]
                vector_base = [partner_row - row, partner_col - col]
                vector_orthogonal = [-vector_base[1], vector_base[0]]
                if [row + vector_orthogonal[0], col + vector_orthogonal[1]] in tree_positions:
                    if [partner_row + vector_orthogonal[0], partner_col + vector_orthogonal[1]] in tree_positions:
                        num_squares += 1

        num_squares //= 2

    print(num_squares)



