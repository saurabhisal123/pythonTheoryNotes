
#Types of Function arguments:5 Types
"""
1.Non-default arguments or positional arguments
2.Default arguments
3.Keyword arguments
4.Non-keyword arguments
5.Arbitrary or variable length arguments
"""
#1.Non-default arguments :arguments specified in the function definition
# and argument values compulsorily we need to specify within the function call.

def display(name,age): #Non-default arguments
    print(name,age)
display("Ajay",35)

#2.Default arguments :arguments specified in the function definition with some
#default values and it is not compulsory to specify within the function call
#If not specified then these default values will be considered

def show(name="Rahul",age=30):
    print(name,age)
show()
show("Ajay")
show("Amar",35)





