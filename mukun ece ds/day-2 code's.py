#day2 program1
"""age=int(input("enter your age-----> "))
mark=float(input("enter the marks of the student----> "))
if age>=18 and mark>=75:
    print("Congrats!! you are elidgble for scholarship")
else:
    print("no scholarship available")"""
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------

#program2
"""age=int(input("enter your age-----> "))
mark=float(input("enter the marks of the student----> "))
if age>=18:
    if mark>=75:
        print("congrats!! you are elidgble for scholarship")
else:
    print("no scholarship available")"""

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------

"""#program3
max=0
a=int(input("enter the value1-----> "))
b=int(input("enter the value2----> "))
c=int(input("enter the value3-----> "))
if a>b or b>c or c>a or c>b:
    if a<b or a<c:
        max=a
    if b>a and b>c:
        max=b
    elif c>a and c>b:
        max=c
print(max," is the largest among the values entered")
print()"""

#------------------------------------------------------------------------------------------------------------------------------------------------------------------

#program4
stu=input("enter student's name----> ")
marks=int(input("enter the total marks----> "))
if marks>=180:
    phy=int(input("enter the score in physics----> "))
    maths=int(input("enter the score in maths----> "))
    if maths>=85 and phy>=75:
        print("you are elidgble for college admission ")
    else:
        print("eligblity criteria not satisfied")
print("***Thankyou_",stu,"***")
