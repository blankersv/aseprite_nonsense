with open('advent4_2026.txt', 'r') as file:
    advent = file.read().splitlines()

    lets_go = True
    part1 = False
    if not lets_go:
        advent = [
            'rgbrgbrgbr', # 3
            '?rv', # 2
            'o??v???y', # 5
            '??bg?v??', # 4
            '??b?????', # 1
            '???' # 1
            ]

        if not part1:
            advent = [
                'rro??',
                '?g',
                '?g???',
                '??r?????',
                '??g?',
                '??',
                'y?v?o',
                '???v',
                '?g??',
                '?y??v?or',
                '????r?o',
                '??',
                '?????',
                '?r??v?r'
            ]
    if not part1:
        newvent = ['']
        for ad in advent:
            newvent[0] += ad
        advent = newvent

    total = 0

    for barcode in advent:
        done = False
        for num_buckets in range(len(barcode)):
            if done == False:
                num_buckets += 1
                buckets = [barcode[ii::num_buckets] for ii in range(num_buckets)]
                for bb in range(len(buckets)):
                    buckets[bb] = ''.join(dict.fromkeys(buckets[bb]))
                    if '?' in buckets[bb]:
                        buckets[bb] = buckets[bb].replace('?', '')
                buckets = [x if x != '' else 'x' for x in buckets]
                if len(buckets) == len([x for x in buckets if len(x) == 1]):
                    done = True
                    total += len(buckets)




        print('total =', total)









