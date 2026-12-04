#Write a Python program to input two lists from the user and merge them into a third list such that:
#(a)  All even numbers appear first.
#(b)  All odd numbers appear afterwards.
#(c)  Both even and odd numbers must be in ascending order.


list1 = []
n1 = int(input("Enter size of first list: "))
for i in range(n1):
    list1.append(int(input("Enter element: ")))

list2 = []
n2 = int(input("Enter size of second list: "))
for i in range(n2):
    list2.append(int(input("Enter element: ")))

evens = []
odds = []

for x in list1 + list2:
    if x % 2 == 0:
        evens.append(x)
    else:
        odds.append(x)

evens.sort()
odds.sort()

merged = evens + odds
print("Merged list:", merged)