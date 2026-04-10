# A friendly program to count how many even numbers are in a list

numbers = [1, 5, 7, 8, 10, 18, 50]

even_count = 0  # start with zero

# Go through each number in the list
for num in numbers:
    if num % 2 == 0:   # check if number is even
        even_count += 1

print("The number of even numbers is:", even_count)