# #Decorators
# def make_multipler(factor):
#     def multiplier(number):
#         return factor*number
#     return multiplier
# double=make_multipler(2)
# triple=make_multipler(3)
# print("double",double)
# print("triple",triple)
# print("double:",double(5))
# print("triple:",triple(5))

# #inspect this hidden memory
# print("Inspect the double memory:",double.__closure__[0].cell_contents)
# print("Inspect the triple memory:",triple.__closure__[0].cell_contents)
# #decorator function with arguments
# def decorator(function):
#     def wrapper(a,b):
#         print("Addition started")
#         result=function(a,b)
#         print("Addition completed")
#         return result
#     return wrapper
# @decorator
# def add(a,b):
#     return a+b
# print(add(4,5))


# #A data science application wants to measure how long  a function takes
# import time
# def timer(function):
#     def wrapper(*args,**kwargs):
#         start=time.time()
#         result=function(*args,**kwargs)
#         end=time.time()
#         print("Execution time",end-start,"seconds")
#         return result
#     return wrapper
# @timer
# def calculate_sum():
#     total=0
#     for i in range(1000000):
#         total+=i
#     return total
# print("Result:",calculate_sum())

# #multiple decorator

#a banking application requires 1. authentication,2.logging create two decorators
def authenticate(function):
    def wrapper(user,*args,**kwargs):
        if user=='admin':
            return function(user,*args,**kwargs)
        print("Authentication failed")
    return wrapper
def log(function):
    def wrapp(*args,**kwargs):
        print("Transaction started")
        result=function(*args,**kwargs)
        print("Transaction complete")
    return wrapp   
@authenticate
@log
def transfer_money(user,amount):
    print("Transferred",amount)
transfer_money("admin",5000)
transfer_money("student",5000)


# #@wrap
# from functools import wraps
# def retry(times):
#     def decorator(function):
#         @wraps(function)
#         def wrapper(*args,**kwargs):
#             for attempt in range(1,times+1):
#                 try:
#                     return function(*args,**kwargs)
#                 except Exception as e:
#                     print("Attempt",attempt,"failed",e)
#             print("All attempts fail")
#         return wrapper
#     return decorator

# @retry(3)
# def connect_server():
#     print("connecting to server..")
#     raise ConnectionError("Server unavailable")
# connect_server()