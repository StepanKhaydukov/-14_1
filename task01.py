list_of_numbers = []
new_list_of_numbers = []
for digit in range(10):
    number = int(input())
    list_of_numbers.append(number)
for j in range(len(list_of_numbers) - 2):
    new_list_of_numbers.append(list_of_numbers[j] + list_of_numbers[j + 2])
print(new_list_of_numbers)