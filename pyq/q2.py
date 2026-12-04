
#Palindromes read the same forwards and backwards (e.g., 121, 1331). Write a Python program that:
#(a)  Defines is_palindrome(n) that checks a number using a while loop with % and // (no string conversion).
#(b)  Reads a lower and an upper limit, prints all palindromic numbers in that range and their count.
#(c)  Extends the idea to a string, ignoring case and spaces ("Nurses Run").


# (a) Check if a number is a palindrome using % and // (no string conversion)
def is_palindrome(n):
    if n < 0:
        return False

    original = n
    reversed_num = 0

    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n = n // 10

    return original == reversed_num


# (c) Check if a string is a palindrome, ignoring case and spaces
def is_string_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


# (b) Read range limits, print palindromic numbers and their count
lower = int(input("Enter lower limit: "))
upper = int(input("Enter upper limit: "))

count = 0
print(f"Palindromic numbers between {lower} and {upper}:")

for num in range(lower, upper + 1):
    if is_palindrome(num):
        print(num, end=" ")
        count += 1

print(f"\nTotal count: {count}")

# Testing part (c)
sample_text = input("\nEnter a string to check: ")  # e.g., "Nurses Run"
if is_string_palindrome(sample_text):
    print(f'"{sample_text}" is a palindrome.')
else:
    print(f'"{sample_text}" is not a palindrome.')