# 40. Write a program to find common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = [x for x in list1 if x in list2]
print("List 1:", list1)
print("List 2:", list2)
print("Common elements:", common)
