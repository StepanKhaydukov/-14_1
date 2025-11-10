number = int(input())
dividers = set()
for diveder in range(1, int((number)**0.5) + 1):
    if number % diveder == 0:
        dividers.add(diveder)
        dividers.add(number // diveder)
dividers_list = list(dividers)
print(dividers_list)