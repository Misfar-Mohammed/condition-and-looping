# Program to reverse a list using a loop (no built-in functions)

names = ["Regyt", "Mirna", "Syifa"]

reversed_list = []  # empty list to store reversed items

# Go through each name one by one
for item in names:
    reversed_list.insert(0, item)   # always insert at the front

print("Reversed list =", reversed_list)