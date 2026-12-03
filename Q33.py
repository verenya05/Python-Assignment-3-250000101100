# 33. Write a program to delete an element from a list using the remove() method.

items = [10, 20, 30, 40, 50]
print("Original list:", items)

val = int(input("Enter element to remove: "))
if val in items:
    items.remove(val)
    print("Updated list:", items)
else:
    print("Element not found in the list.")
