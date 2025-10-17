#program1
#chk target present in list
lst=[5,8,9,6,2,0,4]
if 4 in lst:
        print("yes, the taget value is present")
else:
    print("absence of target value")
    

#------------------------------------------------------------------------------------------------------------------------------------------------------------

#program2
n=int(input("enter the number to be calculated using factorial------> "))
x=1
for i in range(1,n+1):
    x*=i
    print(x)

#------------------------------------------------------------------------------------------------------------------------------------------------------------

#program3
str="malayalam"
x=str[::-1]
y=str[0:9]
if x==y:
    print("yes, it is a pallindrome")
else:
    print("no it is not a pallindrome")

#-------------------------------------------------------------------------------------------------------------------------------------------------------------
    
#program4
s="banana"
c=s.count("a")
print(c)

#-------------------------------------------------------------------------------------------------------------------------------------------------------------
#program5
t=int(input("enter the value to be checked-----> "))
l=1
s=0
if t%2==0:
    print(t*t,"is the value squared")
    l+=t**t
    print(l,"is the sum of even numbers squared")
else:
    print("the number you have entered is not an even number")
