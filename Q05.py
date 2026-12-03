# 5. Write a program to check whether a given string is a palindrome.

text = input("Enter a string: ")
cleaned = text.lower()

if cleaned == cleaned[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
