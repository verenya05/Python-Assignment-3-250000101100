# 13. Write a program to check whether a given string starts and ends with a particular character.

text = input("Enter a string: ")
start_ch = input("Enter starting character: ")
end_ch = input("Enter ending character: ")

print("Starts with", start_ch, ":", text.startswith(start_ch))
print("Ends with", end_ch, ":", text.endswith(end_ch))
