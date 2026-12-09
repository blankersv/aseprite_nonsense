real_thing = False

if real_thing:
    seed = 'cthspkfg'
    password_start = 1402
    password_length = 16

else:
    seed = 'abcde'
    password_start = 60
    password_length = 8


current_password = seed
step = 0
while len(current_password) < password_start + password_length:
    step += 1
    current_password += current_password[step-1:2*step-1][::-1]

print('Password =', current_password[password_start-1:password_start+password_length-1])

for ll in range(len(current_password)):
    if current_password[ll] == 'a':
        print(ll)








