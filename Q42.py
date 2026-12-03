# 42. Write a program to count the frequency of a given element in a list.

items = [10, 20, 10, 30, 10, 40, 20]
target = int(input("Enter element to count: "))

print("List:", items)
print(f"Frequency of {target}:", items.count(target))
