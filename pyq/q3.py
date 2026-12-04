#Write a Python program that reads a positive integer n from the user and:
#(a)  Calculates and prints the factorial of n using a for loop.
#(b)  Calculates and prints the sum of the first n natural numbers (1 + 2 + ... + n).
#(c)  Prints "Invalid input" if n is negative.


n = int(input("Enter a positive integer: "))

# (c) Check if n is negative
if n < 0:
    print("Invalid input")
else:
    factorial = 1
    total_sum = 0

    # (a) & (b) Calculate factorial and sum of first n natural numbers using a for loop
    for i in range(1, n + 1):
        factorial *= i
        total_sum += i

    print(f"Factorial of {n}: {factorial}")
    print(f"Sum of first {n} natural numbers: {total_sum}")