# 35. Write a program to sort a list in ascending and descending order.

numbers = [34, 12, 78, 5, 45, 23]
print("Original list:", numbers)

asc = sorted(numbers)
desc = sorted(numbers, reverse=True)

print("Ascending order:", asc)
print("Descending order:", desc)
