# 47. Write a program to count the occurrences of a given element in a tuple using count().

nums = (1, 2, 3, 2, 4, 2, 5)
target = int(input("Enter element to count: "))

print("Tuple:", nums)
print(f"Occurrences of {target}:", nums.count(target))
