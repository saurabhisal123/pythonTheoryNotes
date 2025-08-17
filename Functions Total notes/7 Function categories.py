
#Categories of functions:

#1.Function without arguments and without return type

#2.Functions with arguments and without return type

#3.Functions with arguments and with return type

#4.Functions without arguments and with return type

#=============================================================================
#1.Function without arguments and without return type

def add():            #without arguments
    x=10
    y=20
    z=x+y 
    print("sum=",z)   #without returntype
add()
#==============================================================================
#2.Functions with arguments and without return type

def add2(x,y):         #with arguments
    z=x+y
    print("sum=",z)    #without returntype
add2(20,30)
print(add2(40,20))
#=============================================================================
#3.Functions with arguments and with returntype
#Note :Functions can also be used for assignments

def add3(x,y):   #with arguments
    z=x+y
    return z     #with returntype
print(add3(30,40))#whatever the function returns is stored within the function call
p=add3(50,30)
print("p=",p)
#==============================================================================
#Advantage of return stmt:
#If the computed results of a function, if to be used in the later part
#of the program, then use return stmt and return a value and store in one
#variable,which can be used by later stmts
#compute tax(10% of sal) and netsalary

salary=int(input("Enter the Salary:"))
def compute():
    tax=salary*0.10
    print("TAX=",tax)
    return tax
t=compute()
netsalary=salary-t
print("NETSALARY=",netsalary)

#=============================================================================
#Can a function return multiple values------>Yes

def display(s1,s2,s3):
    tot=s1+s2+s3
    avg=tot/3
    return tot,avg

x=display(90,80,70)
print(x,type(x))
print("TOTAL=",x[0])
print("AVERAGE=",x[1])
#or
p,q=display(60,70,80)
print("TOTAL=",p)
print("AVERAGE=",q)

#=============================================================================
#4.Functions without arguments and with return type


def add4():     #without arguments
    x=10
    y=20
    z=x+y
    return z    #with returntype
p=add4()
print("p=",p)



























