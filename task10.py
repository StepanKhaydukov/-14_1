list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
range_l = int(input('Enter a lower limit of the range: '))
range_u = int(input('Enter a upper limit of the range: '))

new_list_1 = list1[0:range_l-1] + list1[range_u+1:]
new_list_2 = list2 + list1[range_l-1:range_u+1][::-1]

print(new_list_1, new_list_2)

