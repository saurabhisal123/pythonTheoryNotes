
#Local  and Global variable with same name

x=10            #Global

def display():
    x=20        #Local
    print(x)    #Always local variable is given preference over Global

def show():
    print(x)

display()
show()
