# 37. Write a program to find the second-largest element in a list.

numbers = [12, 45, 78, 23, 78, 56]
unique_numbers = list(set(numbers))

if len(unique_numbers) >= 2:
    unique_numbers.sort()
    print("List:", numbers)
    print("Second-largest element:", unique_numbers[-2])
else:
    print("List does not have a second-largest element.")
