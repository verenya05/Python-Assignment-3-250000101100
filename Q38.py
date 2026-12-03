# 38. Write a program to remove duplicate elements from a list.

numbers = [10, 20, 10, 30, 40, 20, 50, 30]
unique_list = []

for num in numbers:
    if num not in unique_list:
        unique_list.append(num)

print("Original list:", numbers)
print("List without duplicates:", unique_list)
