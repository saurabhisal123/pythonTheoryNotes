
#Function properties

#1.A Function can be called for multiple times
def display():
    print("Hello")
    print("Good Morning!!!")
display()
display()
display()
#==============================================================================
#2.The order in which the functions are defined and the order in which they
#  are called need not be the same

def English():
    print("ABCDEFGHIJ.......")
def Maths():
    print("123456789....")
def Chemistry():
    print("H2O is the chemical name of water!!!")

Maths()
English()
Chemistry()
#=============================================================================
#3. One function can call another function

def hyd():
    print("Hello Hyderabad!!!")
    mumbai()
    
def mumbai():
    print("Hello mumbai!!!")

hyd()
#==============================================================================
#4. We cannot call a function before its definition
"""
display1()
display2()


def display1():
    print("Good Morning!!!")

def display2():
    print("Good Evening!!!")
"""
#=============================================================================
#5.Can i define a function in another function

def compute():
    print("Hello world!!!")
    def show():
        print("Hello India!!!")
    show()
compute()
#show()





































    
