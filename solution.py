# Program: Sum of Even Numbers in a List

n = int(input("Enter the number of elements: "))

numbers = []

for i in range(n):
    x = int(input("Enter a number: "))
    numbers.append(x)

total = 0

for i in numbers:
    if i % 2 == 0:
        total += i

print("Sum of even numbers:", total)