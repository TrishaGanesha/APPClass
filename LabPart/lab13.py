 # #copy a file
# import shutil
# shutil.copy("attendence.txt","marks_backup.txt")
# shutil.copy2("errorInfo.txt","marks_errorInfo.txt")
# print("Files copied successufully")

# #Files copied successufully
# #copy a complete directory
# shutil.copytree("College","MCA_Records_Backup",dirs_exist_ok=True)
# print("Directory Copied successfully")
# #Directory Copied successfully


# #Move a file
# shutil.move("large.txt","MCA_Records_Backup")
# print("file moved successfully")
# #file moved successfully

# import shutil
# #chech disk usage
# total,used,free=shutil.disk_usage(".")
# print("Total space",round(total/(1024**3),2),"GB")
# print("used space",round(total/(1024**3),2),"GB")
# print("Free space",round(total/(1024**3),2),"GB")

# # Total space 237.47 GB
# # used space 237.47 GB
# # Free space 237.47 GB


# #check disk usage
# import os
# import shutil
# folder="MCA_Records_Backup"
# if os.path.exists(folder):
#     shutil.rmtree(folder)
#     print("Removes directory tree recursively")
# else:
#     print(f"The folder '{folder}' does not exist")
# #Removes directory tree recursively



# #Find all text files
# import glob
# files=glob.glob("*.txt")
# for file in files:
#     print(file)

# # attendence.txt
# # errorInfo.txt
# # marks_backup.txt
# # marks_errorInfo.txt
# # output.txt
# # stduent.txt
# # stduents.txt
# # studentrecorde.txt
# # studentrecordes.txt
# # studentrecords.txt
# # students.txt
# # student_backup.txt


#find all types of files in a directory
# import glob
# for file in glob.glob("College/Student/*.txt"):
#     print(file)
# # College/Student\text1.txt
# # College/Student\text2.txt


# #search recursively
# for file in glob.glob("College/Student/**/*.txt",recursive=True):
#     print(file)

# # College/Student\text1.txt
# # College/Student\text2.txt
# # College/Student\text1.txt
# # College/Student\text2.txt

#The same kind of search can be written with pathlib
# from pathlib import Path
# for file in Path("College/Student").rglob("*.txt"):
#     print(file)
# # College\Student\text1.txt
# # College\Student\text2.txt

# #Directory Traversal
# #Traversing directories using os.walk()
# import os
# for root,dirs,files in os.walk("College"):
#     print("\nDirectory:",root)
#     for directory in dirs:
#         print("subdirectory:",directory)
#     for file in files:
#         print("Files",file)
# # College\Student\text2.txt

# # Directory: College
# # subdirectory: Report
# # subdirectory: Student

# # Directory: College\Report
# # Files image.jpeg
# # Files rep.csv

# # Directory: College\Student
# # Files text1.txt
# # Files text2.txt

# #find all python files recursively
# import os
# for root,dirs,files in os.walk("College"):
#     for file in files:
#         if file.endswith(".txt"):
#             print(os.path.join(root,file))
# # College\Student\text1.txt
# # College\Student\text2.txt

# #calculate the total size of file
# #get size=size of file in bytes

# total_size=0
# for root,dirs,files in os.walk("College"):
#     for file in files:
#         path=os.path.join(root,file)
#         try:
#             total_size+=os.path.getsize(path)
#         except OSError:
#             print("could not access:",path)
# print("total size",total_size,bytes)
# # total size 0 <class 'bytes'>

# #using json.dumps() and json.loads()
# import json
# student={"name":"Anu","marks":90,"passed":True}
# json_text=json.dumps(student)#serializtion
# print("Json data:",json_text)

# resorted_student=json.loads(json_text)#deserailation
# print("student name:",resorted_student["name"])
# print("Marks",resorted_student["marks"])
# # Json data: {"name": "Anu", "marks": 90, "passed": true}
# # student name: Anu
# # Marks 90
#volatile because it not stored in memory



# #NON VOLATILE STORED IN MEMORY =dump and load
# #writing json to a file and reading it back
# import json
# student={"roll_no":1,"name":"anu","marks":[90,80,77]}
# #write json to file
# with open("student.json","w",encoding="utf-8") as file:
#     json.dump(student,file,indent=4)
# print("student data saved")

# #read json from the file
# with open("student.json","r",encoding="utf-8") as file:
#     data=json.load(file)
# print("student",data["name"])
# print("marks",sum(data["marks"]))

# # student data saved
# # student anu
# # marks 247

# #Exception Handling in json

# import json
# text='{"name":"anu",age:20}'
# try:
#     data=json.loads(text)
#     print(data)
# except json.JSONDecodeError as error:
#     print("Invalid JSON",error)

# #Invalid JSON Expecting property name enclosed in double quotes: line 1 column 15 (char 14)


# import json
# text='{"name":"anu","age":20}'
# try:
#     data=json.loads(text)
#     print(data)
# except json.JSONDecodeError as error:
#     print("Invalid JSON",error)
# # {'name': 'anu', 'age': 20}

# #updating the existing json file

# # {
# #     "roll_no": 1,
# #     "name": "anu",
# #     "Python_Marks": "50",
# #     "DBMS_Marks": "80",
# #     "Total": 130.0,
# #     "Average": 65.0
# # }
# import json

# filename = "student_project.json"

# with open(filename, "r", encoding="utf-8") as file:
#     student = json.load(file)

# python_marks = float(student["Python_Marks"])
# dbms_marks = float(student["DBMS_Marks"])

# student["Total"] = python_marks + dbms_marks
# student["Average"] = student["Total"] / 2

# with open("student_report.json", "w", encoding="utf-8") as file:
#     json.dump(student, file, indent=4)

# print("Student report created successfully")

# # report created successfully

# #writing student records
# import csv

# students = [
#     ["rollno", "name", "marks"],
#     [1, "anu", 90],
#     [2, "bhanu", 90]
# ]

# # Write data to CSV file
# with open("result.csv", "w", newline="", encoding="utf-8") as file:
#     writer = csv.writer(file)
#     writer.writerows(students)

# # Read data from CSV file
# with open("result.csv", "r", newline="", encoding="utf-8") as file:
#     reader1 = csv.reader(file)
#     for row in reader1:
#         print(row)

# print("CSV file created")
# # #csv file created


# #updating the exisitng csv


# import csv

# filename = "result.csv"

# with open(filename, "r", newline="", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     students = list(reader)
#     fields = reader.fieldnames.copy()

# print("CSV columns:", fields)

# for col in ["Total", "Average"]:
#     if col not in fields:
#         fields.append(col)

# for student in students:
#     python_marks = float(student["python_marks"])
#     dbms_marks = float(student["dbms_marks"])

#     total = python_marks + dbms_marks
#     average = total / 2

#     student["Total"] = total
#     student["Average"] = average

# with open(filename, "w", newline="", encoding="utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames=fields)
#     writer.writeheader()
#     writer.writerows(students)

# print("Existing CSV updated successfully")
# # CSV columns: ['rollno', 'name', 'python_marks', 'dbms_marks']
# # Existing CSV updated successfully

# # rollno,name,python_marks,dbms_marks,Total,Average
# # 1,anu,50,80,130.0,65.0
# # 2,bhanu,90,90,180.0,90.0



# #data cleaning
# import csv,json
# students=[
#     {"rollno":101,"name":"anu","python_marks":90,"dbms_marks":80},
# {"rollno":101,"name":"anu","python_marks":"","dbms_marks":80}]

# fields=["rollno","name","python_marks","dbms_marks"]
# with open("students_reports.csv","w",newline="",encoding="utf-8") as file:
#     writer=csv.DictWriter(file,fieldnames=fields)
#     writer.writeheader()
#     writer.writerows(students)
# print("written in csv")

# ......



# #written in csv