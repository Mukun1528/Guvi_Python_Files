#program1 NESTED LOOPS
"""x=int(input("enter the number of rows"))
t=0
for i in range(x):
    for j in range(i):
        print("*",end=" ")
    print()
for i in range(x):
    for j in range(x):
        print("*",end=" ")
    print()
for i in range(x):
    for j in range(x,i,-1):
        print("*",end=" ")
    print()"""

#------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Functions.py
#program5_calculator(func)
"""def sum(a,b):
    x=a+b
    print(x)
def sub(a,b):
    y=a-b
    print(y)
def prod(a,b):
    z=a*b
    print(z)
def div(a,b):
    w=a//b
    print(w)
def powr(a,b):
    e=a**b
    print(e)
#main.py
val1=int(input("enter the value1"))
val2=int(input("enter the value2"))
add=sum(val1,val2)
subr=sub(val1,val2)
multi=prod(val1,val2)
divide=div(val1,val2)
exp=powr(val1,val2)
print(add,subr,multi,divide,exp)"""

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------


#program3
"""def calsum(a):
    lst=0
    for i in a:
        lst+=int(i)
        return lst
#main.py
l=list(input("enter the list of numbers to be added----> "))
print(l)
add=calsum(l)
print(add)"""

#------------------------------------------------------------------------------------------------------------------------------------------------------------------


#program4
"""def press(l):
    if t in l:
        print("the value is present")
    else:
        print("your value is not present here")
#main.py
a=list(input("enter the list----> "))
t=input("enter the value to be searched-----> ")
s=press(a)
print(s)"""

#------------------------------------------------------------------------------------------------------------------------------------------------------------------ 
    
#program5
"""for i in range(0,16):
    if i%3==0 and i%5==0:
        print("fizzbuzz", i)
    elif i%3==0:
        print("fizz", i)
    elif i%5==0: 
        print("buzz", i)
    else:
        print(i)
    print()"""
    
#----------------------------------------------------------------------------------------------------------------------------------------------------------------

#args and kwargs
"""def rev(x):
    print(x[::-1])
def ar(y):
    a=3.14*y**y
    print("the area of your circle is-----> ",a, "cm^2")
def chk(z):
    if z%2==0:
        print("the number is even-----> ")
    elif z%3==0:
        print("the number is odd-----> ")
    print()   
#main.py    
print()
l="apple"
print(rev(l))
r=float(input("enter the radiaus-----> "))
m=ar(r)
print(m)
c=int(input("enter the number----> "))
n=chk(c)
print(n)"""

#----------------------------------------------------------------------------------------------------------------------------------------------------------------


#program5
"""lst=[1,2,3,4,5]
odds=list(filter(lambda x:x%2==0,lst))
print(odds)
m=list(map(lambda x: x*2,odds))
print(m)"""

#---------------------------------------------------------------------------------------------------------------------------------------------------------------

#program6
"""for i in range(1,6):
    for j in range(1,i+i):
        print(j,end=" ")
    print()"""

#--------------------------------------------------------------------------------------------------------------------------------------------------------------

#
"""lst=list(input("enter your list here-------> "))
l=lsut(filter(lambda x:x<<0,lst))
k=list(map(lambda x:x**2,l))
print(k)"""






















