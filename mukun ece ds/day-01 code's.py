"""#program1
age=int(input("enter your age here ---> "))   #Conditional statements
print("your age is----> ", age)
if age>18:
    print("you are elidgble for your application to liscense")
else:
    print("you are not elidgble for your liscense application criteria")
print()"""
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program2
num=int(input("enter the number to be checked"))
if num>=0:
    print("the number entered is a positive number")
else:
    print("the number is a negative number")"""
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program3
a=int(input("enter the value1----> "))
b=int(input("enter the value2----> "))
print(a+b,"is the result of the sum of values entered")"""
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program4
x=int(input("enter the number to be checked----> "))
if x%2==0:
    print("the number is a even number")
else:
    print("the number entered is an odd number")"""

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""#program5_calculator(func)
def sum(a,b):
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

"""#program6
orders=int(input("enter the no.of.orders----->"))
if orders>=20:
    print("yahhh! you have won a 75% offer coupon")
elif orders>=15:
    print("yahh! you have won a 50% offer coupon")
else:
    print("Oops! better luck next time...")"""

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""#program7
stu=input("enter the name of the student---->")
mark=float(input("enter the mark of the student : "))
if mark>=90:
    print("Rank 'A'")
elif mark>=70:
    print("Rank 'B'")
else:
    print("Rank 'c'")"""
    
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program8
lst=list(input("enter the list-----> "))
l=input("enter the value to be checked------> ")    
if l in lst:
    print("yes it is present")
else:
    print("no it is not there")"""

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""#program for a simple calculator
print("1.sum, 2.subract, 3.multiply, 4.divison, 5.exponential")
ch=input("enter your choice to proceed-----> ")
print("this simple calculator takes only two values")
a=float(input("enter the value to be calculated-----> "))
b=float(input("enter the next value to be calculated-----> "))
if ch=="1":
    sum=a+b
    print("the sum of values entered are-----> ",sum)
elif ch=="2":
    sub=a-b
    print("the subracted value is-----> ",sub)
elif ch=="3":
    prod=a*b
    print("the product of the values entered are-----> ",prod)
elif ch=="4":
    div=a//b
    print("the divided value of the given operands are-----> ",div)
elif ch=="5":
    exp=a**b
    print("the expomential value of the operands are-----> ",exp)
else:
    print("try again please some error may have occured")
print("***Thankyou***")"""

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program10
age=int(input("enter the age of the student-----> "))
mark=float(input("enter  the marks of the students-----> "))
if age>=18 and mark>=75:
    print("you are elidgble for the scholarship...Congrats!!")
else:
    print("no scholarhsip available")"""

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------

age=int(input("enter the age of the student-----> "))
mark=float(input("enter  the marks of the students-----> "))
if age>=18:
    if mark>=75:
        print("you are elidgble for the scholarship...Congrats!!")
else:
    print("no scholarhsip available")

    


    
        
        
        

