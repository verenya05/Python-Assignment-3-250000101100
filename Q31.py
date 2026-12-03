# 31. Write a program to insert an element at a specified position in a list.

items = [10, 20, 30, 40, 50]
print("Original list:", items)

element = int(input("Enter element to insert: "))
position = int(input("Enter index position: "))

items.insert(position, element)
print("Updated list:", items)
