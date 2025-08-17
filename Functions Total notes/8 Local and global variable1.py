
#Local and Global variables

#Local variables:Variables defined within the function and can be accessed
#only within that function and it cannot be accessed from outside that function


#Global Variable :Variables defined outside the function and can be accessed
#                 by all the functions

x=10            #Global varible

def display():
    y=20        #Local variable
    print(x)
    print(y)

def show():
    print(x)
    #print(y)
display()
show()







    
