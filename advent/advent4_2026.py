
def x_in_y(substr, str):
    for ll in range(len(substr)):
        if substr[ll] != '?' and substr[ll] != str[ll]:
            return False
    return True

with open('advent4_2026.txt', 'r') as file:
    advent = file.read().splitlines()

    colors = ['r', 'o', 'y', 'g', 'b', 'v']

    lets_go = False

    part1 = True
    if part1:
        if not lets_go:
            advent = [
                'rgbrgbrgbr', # 3
                #'?rv', # 2
                #'o??v???y', # 5
                #'??bg?v??', # 4
                #'??b?????', # 1
                #'???' # 1
                ]

        total = 0
        for barcode in advent:
            print('barcode =', barcode)
            build = ''
            done = False
            for ll in range(len(barcode)):
                if not done:
                    if barcode[ll] != '?':
                        build += barcode[ll]
                        print('build =', build)
                        expand = build * ((len(barcode) // len(build)) + 1)
                        print('expand =', expand)
                        if x_in_y(barcode, expand):
                            print('len(build) =', len(build))
                            total += len(build)
                            done = True
                    else:
                        old_build = build
                        for color in colors:
                            build = old_build + color
                            print('build =', build)
                            expand = build * ((len(barcode) // len(build)) + 1)
                            print('expand =', expand)
                            if x_in_y(barcode, expand):
                                print('len(build) =', len(build))
                                total += len(build)
                                done = True
                        build = old_build


        print('total =', total)





