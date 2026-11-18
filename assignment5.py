
import random
from datetime import datetime
from collections import Counter
from functools import reduce

# Student marks
students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

# 1. Calculate each student's average
averages = {}

print("===== STUDENT PERFORMANCE ANALYZER =====")

for name, marks in students.items():
    total = reduce(lambda x, y: x + y, marks)
    average = total / len(marks)

    averages[name] = average

    print(f"{name}: Average = {average:.2f}")

# 2. Find the student with the highest average
top_student = max(averages, key=averages.get)

print("\nHighest Average:")
print(f"{top_student}: {averages[top_student]:.2f}")

# 3. Randomly select one student
selected_student = random.choice(list(students.keys()))

print("\nRandomly Selected Student:")
print(selected_student)

# 4. Display the current date
current_date = datetime.now().strftime("%d-%m-%Y")

print("\nCurrent Date:", current_date)

# 5. Classify grades using Counter
grades = []

for average in averages.values():
    if average >= 90:
        grades.append("A")
    elif average >= 80:
        grades.append("B")
    elif average >= 70:
        grades.append("C")
    else:
        grades.append("D")

grade_count = Counter(grades)

print("\nGrade Classification:")
for grade, count in sorted(grade_count.items()):
    print(f"Grade {grade}: {count} student(s)")

# 6. Calculate total marks of all students using reduce()
all_marks = [
    mark
    for marks in students.values()
    for mark in marks
]

grand_total = reduce(lambda x, y: x + y, all_marks)

print("\nTotal Marks of All Students:", grand_total)




