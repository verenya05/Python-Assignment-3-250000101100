# 6. Write a program to count uppercase and lowercase characters in a string.

text = input("Enter a string: ")
upper_count = 0
lower_count = 0

for ch in text:
    if ch.isupper():
        upper_count += 1
    elif ch.islower():
        lower_count += 1

print("Uppercase characters:", upper_count)
print("Lowercase characters:", lower_count)
