#custom Iterator
class Counter:
    def __init__(self,start,end):
        self.current=start
        self.end=end
    def __iter__(self):
        return self
    def __next__(self):
        if self.current<=self.end:
            value=self.current
            self.current+=1
            return value
        raise StopIteration
counter=Counter(1,5)
#number iterable object
#counter iterator object
print(next(counter))
print(next(counter))
print(next(counter))
for number in counter:
    print(number)

# print(next(number))#all has been traversed so error


def counter(start,end):
    for i in range(start,end+1):
        yield i
for number in counter(1,5):
    print(number)
def square_number(n):
    for i in range(1,n+1):
        yield i*i
print("using loop:")


def numbers():
    print("Starting generator\n")
    for i in range(1,4):
        print("Producing:",i)
        yield i

print("creating generator")

g=numbers()
print("Creating generator")
print("Requesting first value")
print(next(g))
print("\n Requesting second value")
print(next(g))


#A server has millions of log records
def read_log(logs):
    for log in logs:
        yield log

def extract_status(logs):
    for log in logs:
        timestamp,user_id,status=log.split(",")
        yield timestamp,user_id,int(status)
def filter_errors(records):
    for timestamp,user_id,status in records:
        if status>=400:
            yield timestamp,user_id,status
logs=["10:01,U101,200","10:02,U102,404","10:03,U103,404"]
data=read_log(logs)
data=extract_status(data)
errors=filter_errors(data)
count=0
for error in errors:
    print(error)
    count+=1
print("total errors",count)

#given a sentence,count how many times each word occurs
from collections import Counter
sen="python data science python machine learning data python"
words=sen.split()
frequency=Counter(words)
print("Freq of words",frequency)
print("Display the most comon words",frequency.most_common(2))
print("Display the most comon words",frequency.most_common(1))
print("Display the most comon words",frequency.most_common(3))
#group students acording to their department
from collections import defaultdict
students=[("Anita","CSE"),("Rahul","ECE"),("Priya","CSE"),("Arjun","ISE")]
departments=defaultdict(list)
for name,department in students:
    departments[department].append(name)
for department,names in departments.items():
    print(department,":",names)


from collections import deque
students=deque(["Siddarath","Ullas","Priya"])
students.append("Triveni")
print("Queue",students)
student=students.popleft()
students.appendleft("Basavanna")
print("Processing",students)
student=students.pop()
print("remaining ",students)
#find the product of all numbers in  alist
from functools import reduce
numbers=[2,3,4,5]
result=reduce(lambda x,y:x*y,numbers)
print("Product",result)

#partial
from functools import partial
def calculate_price(price,tax_rate):
    return price+(price*tax_rate/100)
gst_18=partial(calculate_price,tax_rate=18)
print("Laptop price",gst_18(50000))
print("Moblie price",gst_18(20000))

from itertools import count
serial =count(100)
for i in range(5):
    print(next(serial))
from itertools import cycle
lights=cycle(["red","green","yellow"])
for i in range(8):
    print(next(lights))
from itertools import chain
cse=["suresh","mahesh"]
ece=["harish","reena"]
ise=["meena","teena"]
students=chain(cse,ece,ise)
for student in students:
    print(student)
from itertools import combinations
students=["shinchan","Doremon","Kitersu","Hattori"]
groups=combinations(students,3)
for group in groups:
    print(group)
from itertools import permutations
students=["s","d","k"]
groups=permutations(students,3)
for group in groups:
    print(group)
#product act as cartesian
from itertools import product
sizes=['s','m','l']
colors=["red","blue"]
for item in product(sizes,colors):
    print(item)
#math
#radian default degree to convert to radian
#euclidian n<2 best
import math
x1,y1=2,3
x2,y2=7,9
distance=math.sqrt((x2-x1)**2+(y2-y1)**2)
print("distance euclidian",distance)
#manhattan /city block used 
import math
x1,y1=2,3
x2,y2=7,9
distance=(abs(x2-x1)+abs(y2-y1))
print("distance manhattan",distance)
#chess board,minkowshki n>2 than best
import math
x1,y1=2,3
x2,y2=7,9
distance=((abs(x2-x1)**2)+(abs(y2-y1))**2)**(1/2)
distance1=max((abs(x2-x1),abs(y2-y1)))
print("distance chess board",distance,distance1)

import math
a=16
b=20
num=7.9
print(f"Power of {a}^{b}",pow(a,b))
print("GCD",math.gcd(a,b))
print("LCM",math.lcm(a,b))

#log when used
x=100
print(math.log(x))
print(math.log(100,10))
print(math.log(100,2))

print(math.radians(90))
print(math.radians(45))
print(math.radians(180))
dis=50
angle=40
radian=math.radians(angle)
hei=distance*math.tan(radian)