
#Types of Functions
'''
1.Lambda function or Anonymous function
2.filter function
3.map funtion
4.reduce function
5.zip function
6.boolean function
7.Recursive function
'''
#1.Lambda function :A Function without any name is called as Lambda function
#Syntax for defining a lambda function:
#lambda arguments:Expression
#If a function doesnt have a name,then how to call that function
#-Assign that function to a variable and that variable behaves like the
# function name

#ex: Lambda Function to square a number
f1=lambda x:x**2 #assign lambda function to a variable(f1)
print(f1(10))
print(f1(20))

#Same Task using Normal function
def f2(x):
    return x**2

print(f2(10))
print(f2(20))

#Note: Lambda function can have multiple arguments but only one expression
#ex:
p=lambda x,y:x*y  #here x,y are non-default arguments
print(p(10,20))   #Non-keyword arguments
print(p(x=30,y=20)) #Keyword arguments

#ex:
q=lambda x=10,y=30:x*y
print(q())
print(q(20))
print(q(20,40))




















