# 43. Write a program to find the index of a specified element in a list.

items = [15, 25, 35, 45, 55]
target = int(input("Enter element to find: "))

if target in items:
    print(f"Index of {target}:", items.index(target))
else:
    print("Element not found in the list.")
