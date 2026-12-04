#A system uses a 4-digit numeric password for authentication. Due to a system error, a user has forgotten the password. Write a Python program that:
#(a)  Uses a brute-force strategy to try every combination from 0000 to 9999 against the stored password.
#(b)  Uses a function check_pin(pin) and stops the search as soon as the password is found.
#(c)  Counts and prints the number of attempts made, and states the worst-case number of attempts.


def stored_password(pin):
    stored_pass = "0471"
    return pin == stored_pass
attempt = 0
for i in range(10000):
    guess = f"{i:04d}"
    attempt+=1
    if stored_password(guess):
        print(f"\nThe password is: {guess}")
        print(f"Number of attempts: {attempt}\n")

print("\nThe worst case is 10000 attempts")
