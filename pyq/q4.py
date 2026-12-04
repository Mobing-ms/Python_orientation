#A list marks holds the scores of n students entered by the user. Write a Python program that uses slicing and list methods to:
#(a)  Print every second element starting from the first element, and print the list reversed.
#(b)  Display the top 3 and bottom 3 scores.
#(c)  Calculate the average after excluding the highest and the lowest score.

n = int(input("Enter number of students: "))
marks = []

for i in range(n):
    score = float(input(f"Enter mark for student {i + 1}: "))
    marks.append(score)

# (a) Every second element starting from the first, and the reversed list
print("Every second element:", marks[::2])
print("Reversed list:", marks[::-1])

# Sort a copy of the list so original order isn't lost
sorted_marks = marks.copy()
sorted_marks.sort()

# (b) Top 3 and bottom 3 scores
print("Top 3 scores:", sorted_marks[-3:][::-1])
print("Bottom 3 scores:", sorted_marks[:3])

# (c) Average after excluding the highest and lowest score
if len(sorted_marks) > 2:
    trimmed_marks = sorted_marks[1:-1]
    average = sum(trimmed_marks) / len(trimmed_marks)
    print(f"Average (excluding highest and lowest): {average:.2f}")
else:
    print("Not enough scores to exclude both highest and lowest.")