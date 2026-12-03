# 12. Write a program to find the first and last occurrence of a character using string methods.

text = input("Enter a string: ")
ch = input("Enter the character to search: ")

first_idx = text.find(ch)
last_idx = text.rfind(ch)

if first_idx != -1:
    print("First occurrence index:", first_idx)
    print("Last occurrence index:", last_idx)
else:
    print("Character not found in the string.")
