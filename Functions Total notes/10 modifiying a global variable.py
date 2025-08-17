
#Modifying a global variable from within a function


x=10          #Global variable
def display():
    global x#Forward declaration->This declaration tells that the global variable
            #value is going to get modified in the later stmts
    x=20
    print(x)

def show():
    print(x)

show()
display()
show()
    
