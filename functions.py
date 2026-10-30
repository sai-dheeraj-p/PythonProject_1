a1='-'*99
#positional arguments
def rectangle_area(length, width):
    return length * width
print(rectangle_area(10, 5))
print(a1)
#keyword arguments
def student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)
student(course="Python", name="Alex", age=20)
print(a1)
#default arguments
def final_price(price, discount=10):
    return price - (price * discount / 100)
print(final_price(1000))
print(final_price(1000, 20))
print(a1)
#variable-length arguments *args
def add(*args):
    total = 0
    for num in args:
        total += num
    return total
print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40))
print(a1)
#variable-length arguments **kwargs
def employee(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
employee(name="Alex", age=25, salary=30000, department="IT")
print(a1)
#find the first , last digit
def get_first_digit(x):
    while x>=10:
        x=x//10
    return x
def get_last_digit(x):
    while x>=10:
        x=x%10
    return x
n=int(input("enter a number :"))
print(get_first_digit(n))
print(get_last_digit(n))
print(a1)
#prime factorization
def primefactors(n):
    factors = []
    d=2
    while d * d <= n:
        while n%d == 0:
            factors.append(d)
            n=n//d
        d=d+1
    if n > 1:
        factors.append(n)
    return factors

n=int(input("enter a number :"))
print(primefactors(n))
print(a1)
#optimized prime factorization
def primefactors1(n):
    factors = []
    while n%2==0:
        factors.append(2)
        n=n//2
    d=3
    while d*d<=n:
        while n%d==0:
            factors.append(d)
            n=n//d
        d=d+2
    if n > 1:
        factors.append(n)
    return factors
n=int(input("enter a number :"))
print(primefactors1(n))
print(a1)
#volume of cube and rect
def cube_volume(s):
    return s**3
def rectangle_volume(l,w,h):
    return l*w*h
m=input("which volume would you like to find out? (cube/rectangle) :")
if m == "cube":
    s=int(input("enter the dimensions 's' :"))
    print(cube_volume(s))
elif m == "rectangle":
    l=int(input("enter the length 'l' :"))
    w = int(input("enter the width 'w' :"))
    h = int(input("enter the height 'h' :"))
    print(rectangle_volume(l,w,h))
else:
    print("please choose between cube and rectangle.")
print(a1)
#sum()-default arguments
def add(*args):
    return sum(args)
args=list(map(int,input("enter any number of arguments:").split()))
print(add(*args))