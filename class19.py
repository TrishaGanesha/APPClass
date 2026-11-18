#decorators function takes another function as input which add or modifyies certain behaviour of existing  function  and returns a new function
#wrapper class nested function 
def changecase(function):
    def innerfunc():
        return function().upper
    return innerfunc
@changecase
def message():
    return "Namah Shivaya"

print(message())

def greet():
    return "hello"
message=greet
print(message())


#closure
def make_mul(factor):
    def mul(number):
        return factor*number
    return mul
doub=make_mul(2)
print(doub(5))

def outer(name):
    def inner():
        print(name)
    inner()
