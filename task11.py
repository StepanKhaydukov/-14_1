number_list = list(map(int, input().split()))
command = input()
number_list_copy = number_list[:]

direction = command[0]
shift = int(command[1:])
precise_shift = shift % len(number_list)

if direction == 'R':
    for index in range(len(number_list)):
        number_list[index] = number_list_copy[(index - precise_shift) % len(number_list)]
else:
    for index in range(len(number_list)):
        number_list[index] = number_list_copy[(index + precise_shift) % len(number_list)]

print(number_list)
