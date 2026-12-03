# 32. Write a program to append five elements to an existing list.

items = [1, 2, 3]
print("Original list:", items)

for i in range(5):
    val = int(input(f"Enter element {i + 1} to append: "))
    items.append(val)

print("Updated list:", items)
