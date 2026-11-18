#recursive algo=binary trees ,file and directory,divide and conquer,graphs,file and direcotry
#limitation =not efficient solution.it consume stack memory and some recursive algo repeat the same calculation 
#for suitable problems use iterative sol
#recusrive function to cal sum of digits
l=[]
def sum_of_digits(n):
    if n == 0:
        return l
    l.append(n % 10)
    return sum_of_digits(n // 10)

x=sum_of_digits(2026)
print(sum(l))

def cal(n,val,res):
    if n==0:
        return res+val
    res=res+val
    return cal(n//10,n%10,res)
x=cal(2026,0,0)
print(x)
#reverse a string

#DP
#memoization:results of previously calculated
#lru=least recently used
#fibonacii using lru
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)
#try time stamp using t used in ada

memo={}

