# 34. Write a program to delete an element from a specified index using pop().

items = [10, 20, 30, 40, 50]
print("Original list:", items)

idx = int(input("Enter index to pop: "))
if -len(items) <= idx < len(items):
    removed = items.pop(idx)
    print("Removed element:", removed)
    print("Updated list:", items)
else:
    print("Index out of range.")
