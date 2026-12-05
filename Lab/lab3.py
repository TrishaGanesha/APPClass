#recursive for sum of n numbers
def sumofn(n):
    if n==0:
        return 0
    return n+sumofn(n-1)
x=sumofn(10)
print("sum of 10 is",x)

#Generate fibonacci series using recursion
def fibofn(n):
    if n==0 or n==1:
        return n
    return fibofn(n-1)+fibofn(n-2)
for i in range(5):
    print(fibofn(i),end=" ")
#Lambda
#check give number is positive or not
res=lambda x:"Positive" if x>0 else "Negative"
print(res(-2))
print(res(2))
#built in used in lambda
#sorted,map(iteratively maps to the value),filter(based on condition it filters),reduce,
#an online store that helps to calculate the discounted price of a product
price=float(input("Enter the Product Price:"))
discount=float(input("entre Discount Percentage:"))
final_price=lambda p,d:p-(p*d/100)
print("Final Price:",final_price(price,discount))

#a student has marks stored as a list
#The system needs to increase every mark by 5 bonus marks,subject to a maximum of 100
marks=list(map(int,input("enter marks separated by spaces:").split()))
updated_marks=list(map(lambda x:min(x+5,100),marks))
print("Original marks:",marks)
print("Updated marks:",updated_marks)

#university provides scholarship to students who score at least 80 marks
student_marks=list(map(int,input("enter marks of student:").split()))
shortlisted_stu=list(filter(lambda x:x>=80,student_marks))
print("Original marks:",marks)
print("short listed student:",shortlisted_stu)

n=int(input("enter the number of students"))
l=[]
for i in range(n):
    a=input("enter the name of student")
    b=int(input("enter the marks"))
    l.append([a,b])
shortlisted_stu=list(filter(lambda x:x[1]>80,l))
shortlisted_names = [student[0] for student in shortlisted_stu]
print("Shortlisted students:", shortlisted_names)

#A university has student records containing names and marks
#The records need to be arranged according to marks in descending order
students=[("Anu",85),("Mahesh",78),("Tanu",89)]
students=sorted(students,key=lambda student:student[1],reverse=True)
print("Student sorted by marks:")
for student in students:
    print(student)

#an online store has a list of product prices
#The system must :
#-Add 18% GST to every product
#-Consider only product costing more than 500 after GST
#-Calculate the total using reduce()

from functools import reduce
prices=list(map(float,input("enter product prices").split()))
prices_with_gst=list(map(lambda x:x*1.18,prices))
filtered_prices=list(filter(lambda x:x>500,prices_with_gst))
total=reduce(lambda x,y:x+y,filtered_prices,0)
print("Original prices",prices)
print("price with GST",prices_with_gst)
print("selected product above 500",filtered_prices)
print("total",total)


# Simple program to calculate percentage and grade

# Function to calculate percentage and grade using *args
def calscore(n, *marks):
    percentage = sum(marks) / n
    if percentage >= 90:
        grade = 'O'
    elif percentage >= 80:
        grade = 'A'
    elif percentage >= 70:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    else:
        grade = 'D'
    return percentage, grade
#o if per>90
#else A+ if percent>80


# Input
n = int(input("Enter number of courses: "))
name = input("Enter student name: ")

marks_list = []
for i in range(n):
    m = int(input(f"Enter marks for course {i+1}: "))
    marks_list.append(m)

# Call function using *args
per, grade = calscore(n, *marks_list)

# Output
print(f"\n{name}'s Report")
print(f"Marks: {marks_list}")
print(f"Percentage: {per:.2f}%")
print(f"Grade: {grade}")
#Scenario1-Electricity bill calculator an electricity board wants a develop a python based billing system for different categories of consumers
#The billing rules are:
#Consumer_Category   Rate_per_unit
#Domestic               5
#Commercial              8
#Heavy load              12
#billing rule:the first 120 units are free for every consumer category
#if consumption exceeds 120 units the consumer is charged only for the unit consumed beyond 120.