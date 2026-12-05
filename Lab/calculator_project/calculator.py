import math
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "cannot div by 0"
    return a/b
def power(a,b):
    return math.pow(a,b)
def square_root(a):
    if a<0:
        return "Invalid"
    return math.sqrt(a)