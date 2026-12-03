# 49. Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

t = (10, 20, 30, 40)
print("Original tuple:", t)

try:
    t[1] = 25
except TypeError as e:
    print("Immutability error:", e)

modified_tuple = t[:1] + (25,) + t[2:]
print("Modified tuple using concatenation:", modified_tuple)
