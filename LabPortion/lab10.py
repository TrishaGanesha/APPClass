# #closure is a function that remembers
# #enclosing scope=scope of outer function
# #local scope =scope of inner function
# def outer():
#     message="Hello MCA students"
#     def inner():
#         print(message)
#     return inner
# greet=outer()
# greet()
# print("inspect closure:\n",greet)
# print("inspect using __closure__\n",greet.__closure__)
# print("cell content",greet.__closure__[0].cell_contents)


#why nested function=only when the criteria is satisfied
def process_marks(marks):
    def is_valid(mark):
        return 0<=mark<=100
    for mark in marks:
        if is_valid(mark):
            print(mark)
process_marks([90,45,67,-1])

#lexical scope 
#LEGB(local,enclosing,global,builtin method)#priority given when used

# college="Amrita University"#Global scope
# def create_result(student_name):#student_name is free variable
#     course="MCA"#enclosing scope
#     def display_result(marks):#marks is local parameter
#         result="Pass" if marks>=40 else "Fail"
#         print("student:",student_name)#student_name is
#         print("course:",course)#print()
#         print("college:",college)#not local or enclosing
#         print("result:",result)#result is local scope
#         print("python:",python_version)#not local or 
#     return display_result
# python_version="Python 3.13"
# result=create_result("Shantha")
# result(85)


# #student marks grade calculator
# def create_grade_calculator(pass_marks):
#     def calculate(marks):
#         if marks>=pass_marks:
#             return "Pass"
#         else:
#             return "Fail"
#     return calculate
# ug_grade_checker=create_grade_calculator(40)
# pg_grade_checker=create_grade_calculator(40)

# print("Result",ug_grade_checker(50))
# print("Result",pg_grade_checker(40))

#non local=same variable with 2 scope making 
# def create_account(initial_balance):
#     balance=initial_balance
#     def deposit(amount):
#         nonlocal balance
#         balance=balance+amount
#         return balance
#     return deposit
# accont=create_account(5000)
# print(accont(1000))

#multiple closure
def create_counter():
    count=0
    def counter():
        nonlocal count
        count+=1
        return count
    return counter
counter1=create_counter()
counter2=create_counter()
print(counter1())
print(counter1())
print(counter2())
#diff nested function vs closure