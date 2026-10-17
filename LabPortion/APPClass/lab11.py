# #introspection method
# type()
# id()
# help()
# callable()
# isinstance()
# issubclass()
# hasattr()
# globals()
# locals()
# #reflection
# getattr()
# setattr()
# delattr()
# class Student:
#     name='Sudhi'
#     def display():
#         pass
# student=Student()
# field=input("enter attribute name:")
# value=input("enter attribute value")
# setattr(student,field,value)
# print("Updated value:",getattr(student,field))
# print(f"Student has attribute{field}:",hasattr(student,field))
# for i in dir(Student):
#     if not i.startswith("__"):
#         print(""),i
# if hasattr(student,field):
#     delattr(student,field)
#     print(f"Attribute '{field}:',deleted successfully")
# print(f"student has attribute{field}:",hasattr(student,field))




# class Student:
#     name = "Sudhi"

#     def display(self):
#         print("Hello", self.name)

# student = Student()

# # Introspection

# # 1. type()
# print(type(student))

# # 2. id()
# print(id(student))

# # 3. help()
# help(Student)

# # 4. callable()
# print(callable(student.display))

# # 5. isinstance()
# print(isinstance(student, Student))

# # 6. issubclass()
# print(issubclass(Student, object))

# # 7. hasattr()
# print(hasattr(student, "name"))

# # 8. globals()
# print(globals())

# # 9. locals()
# def test():
#     x = 10
#     print(locals())

# test()

# # Reflection

# # 10. getattr()
# print(getattr(student, "name"))

# # 11. setattr()
# setattr(student, "name", "Rahul")
# print(student.name)

# # 12. delattr()
# delattr(student, "name")
# print(hasattr(student, "name"))

# # 13. dir()
# print([i for i in dir(Student) if not i.startswith("__")])
#output
# enter attribute name:t
# enter attribute value9
# Updated value: 9
# Student has attributet: True


# Attribute 't:',deleted successfully
# student has attributet: False
# PS C:\APPClass> & "C:\Program Files\Python314\python.exe" c:/APPClass/lab11.py
# enter attribute name:marks
# enter attribute value60
# Updated value: 60
# Student has attributemarks: True


# Attribute 'marks:',deleted successfully
# student has attributemarks: False

# 1. type()
# <class '__main__.Student'>
# <class 'type'>
# <class 'str'>

# 2. id()
# Object ID: 2585702385376

# 3. help()
# Help on class Student in module __main__:                                                                    

# class Student(builtins.object)
#  |  Methods defined here:
#  |
#  |  display(self)
#  |
#  |  ----------------------------------------------------------------------
#  |  Data descriptors defined here:
#  |
#  |  __dict__
#  |      dictionary for instance variables
#  |                                                                                                           
#  |  __weakref__
#  |      list of weak references to the object
#  |
#  |  ----------------------------------------------------------------------
#  |  Data and other attributes defined here:
#  |
#  |  age = 20
#  |
#  |  name = 'Sudhi'


# 4. callable()
# Student class: True
# Student object: False
# display method: True

# 5. isinstance()
# True
# True

# 6. issubclass()
# True

# 7. hasattr()
# Has name: True
# Has age: True
# Has marks: False

# 8. globals()
# Global variable student exists: True
# Global variable names: ['__name__', '__doc__', '__package__', '__loader__', '__spec__', '__builtins__', '__file__', '__cached__', 'Student', 'student', 'field', 'value', 'i']

# 9. locals()
# Local variables: {'local_name': 'Sudhi', 'local_age': 20}

# 10. getattr()
# Name: Sudhi
# Age: 20
# Missing attribute: Not found

# 11. setattr()
# Updated age: 21
# New marks: 95

# 12. delattr()
# Marks attribute exists: False

# 13. dir()
# age
# display
# name

# 14. Interactive reflection
# Enter attribute name: marks
# Enter attribute value: 67
# Updated value: 67
# Student has attribute 'marks': True

# Student attributes:
# age = 21
# display = <bound method Student.display of <__main__.Student object at 0x0000025A07DF46E0>>
# marks = 67
# name = Sudhi

# #id
# a=[10,20,30]
# b=a
# c=[10,20,30]
# print("ID of a",id(a))
# print("a and b are the same object:",a is b)
# print("a and c are the same object:",a is c)
# print("a and c have same identity:",id(a)==id(c))

# ID of a 2671395911360
# a and b are the same object: True
# a and c are the same object: False
# a and c have same identity: False


# print(dir(Student))#prints everything which are not even defined
# #['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__firstlineno__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__static_attributes__', '__str__', '__subclasshook__', '__weakref__', 'display', 'name']
# for attribute in dir(Student):#prints entity which are present
#     if not attribute.startswith("__"):
#         print(attribute)

# # display
# # name


# class Pets:pass
# class Dog(Pets):pass
# print(issubclass(Dog,Pets))
# print(isinstance(Dog,Pets))
# #True
# #False

# x=True
# print(isinstance(x,int))#boolean is part of int True=1
# #True


# print(callable(Student))#class name invoking the constructor
# #True
# # print(callable(display))
# # print(callable(name))
# print(callable(student.name))
# #False



# #help
# import math
# help(math.sqrt)

#Help on built-in function sqrt in module math:                                                               

# sqrt(x, /)
#     Return the square root of x.


#local and global
x = 10

# def use_value():
#     x_local = 30
#     print("local","x_local" in locals())  # True
#     print("global","x" in globals())       # True
# use_value()
# local True
# global True



# Create a file and enter values
# with open("large.txt", "w", encoding="utf-8") as file:
#     value = input("Enter the text to store in the file: ")
#     file.write(value)

# print("Data saved successfully!")

# search_id=input("Enter record ID").strip()
# found=False
# with open("large.txt","r",encoding="utf-8") as file:
#     for line in file:
#         line=line.strip()
#         record_id=line.split(":")[0].split()[1]
#         if record_id==search_id:
#             print("Record found",record_id)
#             found=True
#             break


# with open("large.txt", "w", encoding="utf-8") as file:
#     n = int(input("Enter number of records: "))

#     for i in range(n):
#         print(f"\nEnter record {i + 1} details:")
#         record_id = input("Enter record ID: ")
#         name = input("Enter name: ")
#         age = input("Enter age: ")

#         file.write(f"ID: {record_id}\n")
#         file.write(f"Name: {name}\n")
#         file.write(f"Age: {age}\n\n")

# print("\nFile created and data saved successfully!")

# # Read the file
# print("\nFile contents:")

# with open("large.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(line, end="")

# # Extract record IDs safely
# print("\n\nRecord IDs:")

# with open("large.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         if ":" in line and line.strip().startswith("ID:"):
#             record_id = line.split(":")[0].strip()[1]
#             print(record_id)

#encoding and deconding
# text="ಕನ್ನಡ"
# encoded_text=text.encode("utf-8")
# print(encoded_text)
# print(encoded_text.decode("utf-8"))



# with open("output.txt","w",encoding="utf-8",buffering=4096) as file:
#     for i in range(1001):
#         file.write(f"Student record {i+1}\n")
#     print("buffer flushing",file.flush)#push temp data underlying file system(os)
# print("records written successfully")
#buffer flushing <built-in method flush of _io.TextIOWrapper object at 0x000002C11E074820>
#records written successfully
#write to and read a bianry file

# data=bytes([65,66,67,68,69])
# with open("student.bin","wb") as file:
#     file.write(data)
# print("Binary data written succesfully")

# with open("student.bin","rb") as file:
#     data=file.read()
# print(data)
# print("number of bytes",len(data))
# Binary data written succesfully
# b'ABCDE'
# number of bytes 5

#byte streaming
#byte array is mutable the values not the size
#byte is immutable sequene of bytes
#io.BytesIO-an in memory binary stream

# data=bytes([65,66,67])
# print("Bytes",data)
# data[0]=90
# print("modified data",data)
#   File "c:\APPClass\lab11.py", line 353, in <module>
#     data[0]=90
#     ~~~~^^^
# TypeError: 'bytes' object does not support item assignment

# mutable_bytearray=bytearray([65,66,67])
# mutable_bytearray[0]=90
# print("modified bytes",mutable_bytearray)
# print("as text:",mutable_bytearray.decode('ascii')) #using memory to perform the operations
# modified bytes bytearray(b'ZBC')
# as text: ZBC


#io.BytesIO class acts like binary file stores in memory not in file
#its contents in memory
# from io import BytesIO
# stream=BytesIO()
# stream.write(b"Hello MCA")
# print("Position after writing",stream.tell())
# stream.seek(0)
# data=stream.read()
# print("Data",data)
# print("getvalue():",stream.getvalue())
# print("As text:",data.decode("utf-8"))

# Position after writing 9
# Data b'Hello MCA'
# getvalue(): b'Hello MCA'
# As text: Hello MCA



#serialization (object to  bytesor a storable representation)and deserialization(r to o)
#used in saving student record,transferring data b/w systems,saving model object or application state,caching computation results

#common serialization approaches
#pickle,json,csv
# pickle.dump(obj,file),pickle.load(file),pickle.dumps(obj),pickle.loads(data)

# import pickle
# #develop a menu driven program that allows users to 
# import os
# filename="student_records.pkl"#advise not use pkl extentsion in network possible of attack
# def load_records():
#     if os.path.exists(filename):
#         with open(filename,"rb") as file:
#             return pickle.load(file)
#         return []
# def save_records(records):
#     with open(filename,"wb") as file:
#         pickle.dump(records,file)
# def add_student(records):
#     roll_no=input("enter roll number").strip()
#     if any(s["roll no"]==roll_no for s in records):
#         print("roll number already exists")
#         return
#     name=input("enter name:").strip()
#     marks=float(input("enter marks:"))
#     records.append({"roll no",roll_no,"name",name,"marks",marks})
#     save_records(records)
#     print("student records saved")
# def display_students(records):
#     if not records:
#         print("no records available")
#         return
#     for student in records:
#         print(student)

# def search_student(records):
#     roll_no=input("enter the roll number to search:").strip()
#     for student in records:
#         student["roll_no"]==roll_no
#         print("record found:",student)
#         return
#     print("student not found")
# records=load_records()
# while True:
#     print("1add student")
#     print("2display student")
#     print("3search student")
#     print("4exits")



import pickle
import os

filename = "student_records.pkl"


def load_records():
    if os.path.exists(filename):
        with open(filename, "rb") as file:
            return pickle.load(file)
    return []


def save_records(records):
    with open(filename, "wb") as file:
        pickle.dump(records, file)


def add_student(records):
    roll_no = input("Enter roll number: ").strip()

    if any(s["roll_no"] == roll_no for s in records):
        print("Roll number already exists!")
        return

    name = input("Enter name: ").strip()

    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Invalid marks! Enter a number.")
        return

    records.append({
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    })

    save_records(records)
    print("Student record saved successfully!")


def display_students(records):
    if not records:
        print("No records available.")
        return

    for student in records:
        print(student)


def search_student(records):
    roll_no = input("Enter roll number to search: ").strip()

    for student in records:
        if student["roll_no"] == roll_no:
            print("Record found:", student)
            return

    print("Student not found!")


# Main program
records = load_records()

while True:
    print("\n--- STUDENT RECORD MENU ---")
    print("1. Add student")
    print("2. Display students")
    print("3. Search student")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student(records)

    elif choice == "2":
        display_students(records)

    elif choice == "3":
        search_student(records)

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please enter 1 to 4.")
#  STUDENT RECORD MENU ---
# 1. Add student
# 2. Display students
# 3. Search student
# 4. Exit
# Enter your choice: 1
# Enter roll number: 2
# Enter name: r
# Enter marks: 34
# Student record saved successfully!

# --- STUDENT RECORD MENU ---
# 1. Add student
# 2. Display students
# 3. Search student
# 4. Exit
# Enter your choice: 2
# {'roll_no': '2', 'name': 'r', 'marks': 34.0}

# --- STUDENT RECORD MENU ---
# 1. Add student
# 2. Display students
# 3. Search student
# 4. Exit
# Enter your choice: 3
# Enter roll number to search: 2
# Record found: {'roll_no': '2', 'name': 'r', 'marks': 34.0}

# --- STUDENT RECORD MENU ---
# 1. Add student
# 2. Display students
# 3. Search student
# 4. Exit
# Enter your choice: 4
# Exiting program...
# PS C:\APPClass> 
# fwd-i-search: _