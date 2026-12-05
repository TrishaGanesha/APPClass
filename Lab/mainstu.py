#An MCA department wants to separate wants to separate student result calculations from the main program
from student_project.student_result import calculate_total
from student_project.student_result import calculate_percentage
from student_project.student_result import calculate_grade


n = int(input("Enter the number of subjects: "))

marks = []

for i in range(n):
    mark = float(input(f"Enter marks for Subject {i + 1}: "))
    marks.append(mark)

total = calculate_total(marks)
percentage = calculate_percentage(marks)
grade = calculate_grade(percentage)
print("\n---Student Result---")
print("Marks",marks)
print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
print("Grade",grade)


