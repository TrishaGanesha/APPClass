with open("studentrecords.txt","a") as file:
    n=int(input("enter number of students"))
    for i in range(n):
        roll=input("enter Roll Number:")
        name=input("enter name:")
        course=input("enter course:")
        marks=input("enter marks:")
        file.write(f"{roll},{name},{course},{marks}\n")
print("students records saved")
print("\nstudent records")
with open("studentrecords.txt","r") as file:
    for line in file:
        roll,name,course,marks=line.strip().split(",")
        print("\nRoll number:",roll)
        print("name:",name)
        print("coures:",course)
        print("marks:",marks)
roll_search=input("enter roll number to search:")
with open("studentrecords.txt","r") as file:
    for line in file:
        roll,name,course,marks=line.strip().split(",")
        if roll==roll_search:
            print("\nStudent found:")
            print("Roll Number:",roll)
            print("Name:",name)
            print("Course:",course)
            print("Marks:",marks)
            break
        else:
            print("student not found.")
with open("studentrecords.txt","r")as source:
    content=source.read()

with open("student_backup.txt","w")as destination:
    destination.write(content)

print("Backup created successfully.")