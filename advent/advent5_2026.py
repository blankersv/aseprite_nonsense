from itertools import permutations

with open('advent5_2026.txt', 'r') as file:
    advent = file.read().splitlines()
    # [bksp] [0->3] [*6] [7] [oct] [*8] [1] [1->9] [/2]

the_real_thing = True

if not the_real_thing:
    advent = ['[9] [*9] [/2] [1->9] [oct] [bksp]']

buttons = advent[0].split(' ')
values = ['0']
checked_values = []
num_checked_values = len(checked_values)
new_num_checked_values = -1

#for press in range(3): # use this instead of the while for part 1
while num_checked_values != new_num_checked_values:
    num_checked_values = new_num_checked_values
    for vv in range(len(values)):
        checked_values.append(values[vv])
        for button in buttons:
            new_value = values[vv]
            if '*' in button: # button == [*A]
                if int(values[vv]) * int(button[2:-1]) < 10000:
                    new_value = str(int(values[vv]) * int(button[2:-1]))
            elif '/' in button: # button == [/A]
                new_value = str(int(values[vv]) // int(button[2:-1]))
            elif '-' in button: # button == [A->B]
                new_value = values[vv].replace(button[1:button.index('-')], button[button.index('>')+1:-1])
            elif button[1] == 'o': # button == [oct]
                if int(oct(int(values[vv]))[2:]) < 10000:
                    new_value = oct(int(values[vv]))[2:]
            elif button[1] == 'b': # button == [bksp]
                if len(values[vv]) < 2:
                    new_value = '0'
                else:
                    new_value = values[vv][:-1]
            else: # button == [A]
                if values[vv] == '0':
                    new_value = button[1:-1]
                else:
                    if int(values[vv] + button[1:-1]) < 10000:
                        new_value = values[vv] + button[1:-1]
            values.append(new_value)

    values = list(set([val for val in values if val not in checked_values]))
    new_num_checked_values = len(checked_values)

values = values + checked_values
print('sum =', sum([int(x) for x in values]))

not_used = [x for x in range(10000) if str(x) not in values]

print(not_used)
print(len(not_used))





