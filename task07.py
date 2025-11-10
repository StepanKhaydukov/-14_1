list_of_number = list(map(int, input('Enter a number ').split()))
even_sum = 0
odd_sum = 0
for number in list_of_number:
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number
print(even_sum, odd_sum)