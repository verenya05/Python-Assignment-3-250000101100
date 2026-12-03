# 7. Write a program to count the number of digits, alphabets and special characters in a string.

text = input("Enter a string: ")
digits = 0
alphabets = 0
special = 0

for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        alphabets += 1
    else:
        special += 1

print("Alphabets:", alphabets)
print("Digits:", digits)
print("Special characters:", special)
