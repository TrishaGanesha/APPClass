#Exception Handling
#Name error,value error
#common exception types
#zeroDivisionError
#ValueError
#NameError
#TypeError
#IndexError
#KeyError
#FileNotFound
#NameError
#AttributeError
#AssertionError
#try catch else finally
#try catch finally

#Handling Multiple Exception
#raise-Expilicitly raising an exception
#assertions is used to check whether a condition is expected to be true
#in sinlge exception using comma multiple exception is handled
"""try:
    print(x)
except NameError:
    print("variable x is not defined")
except:
    print("something else went wrong")
try:
    a=int(input("enter the value of a:"))
    b=int(input("enter the value of b:"))
    print(a/b)
except ValueError:
    print("please enter valid interger values")
except ZeroDivisionError:
    print("cannot divide by zero")
try:
    number=int(input("enter a number:"))
    result=100/number
    print(result)
except(ValueError,ZeroDivisionError) as error:
    print("error:",error)

try:
    print("Hello")
except:
    print("something went wrong")
else:
    print("nothing went wrong")
try:
    number=int(input("enter a number:"))
    result=100/number
except(ValueError,ZeroDivisionError) as error:
    print("error:",error)
else:
    print("Result:",result)
with open("stduent.txt","w") as file:
      data=file.read()
try:
    f=open("students.txt","w")
    try:
        f.write("Hello world")
    except:
        print("something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("something went wrong when reading to the file")
#raise-Explicitly raising an exception
age=int(input("enter the age:"))
if age<0:
    raise ValueError("Age cannot be negative")
print("Age",age)

#raise an exception if marks are not between 0 and 100
marks=int(input("enter marks"))
if marks<0 or marks>100:
    raise ValueError("Marks must be between 0 and 100")

#assert statement is used to test if a condition is true
#if the condition is false.an asserterror exception is raised
age=20
assert age>=18
print("Eligible")
def calculate_average(marks):
    assert len(marks)>0,"Marks list cannot be empty"
    return sum(marks)/len(marks)
marks=[2,3,5,6]
marks1=[]
print(calculate_average(marks))
print(calculate_average(marks1))"""

#user defined exception
class InvalidMarksError(Exception):
    pass
marks=int(input("enter marks:"))
try:
    if marks<0 or marks>100:
        raise InvalidMarksError("Marks must be 0 and 100")
    print("Marks:",marks)
except InvalidMarksError as error:
    print("Error:",error)