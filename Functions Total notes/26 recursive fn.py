

#Recursive function: A function which is called by itself is known as a recursive function.

x=1                    #global variable
def recur():
    print("hello")
    global x     #Forward declaration
    while(x<=5):
        x=x+1  #x+=1
        recur()
        
recur()
